/**
 * Nutrition API Service
 * Integrates with backend nutrition APIs (Malaysian + International)
 * Optimized for performance with caching and request batching
 */

const API_BASE_URL = import.meta.env.VITE_API_URL || '';

// Configuration constants
const CONFIG = {
  REQUEST_TIMEOUT: 45000, // 45 seconds timeout
  DEFAULT_SEARCH_LIMIT: 10,
  CACHE_TTL: 5 * 60 * 1000, // 5 minutes
  MAX_RETRY_ATTEMPTS: 3, // Increased retry attempts
  BATCH_SIZE: 5, // Number of requests to batch together
  CIRCUIT_BREAKER_THRESHOLD: 5, // Failures before circuit opens
  CIRCUIT_BREAKER_TIMEOUT: 60000 // 60 seconds before circuit closes again
};

// Malaysian food keywords (externalized for easy updates)
const MALAYSIAN_KEYWORDS = [
  'nasi', 'mee', 'laksa', 'rendang', 'satay', 'roti', 'kuih',
  'lemak', 'goreng', 'ayam', 'ikan', 'sambal', 'kerabu', 'ulam',
  'cendol', 'teh tarik', 'milo', 'char kway', 'asam pedas',
  'percik', 'dagang', 'rebus', 'bakar', 'canai', 'tissue'
];

/**
 * Custom error class for API errors
 */
class NutritionApiError extends Error {
  constructor(message, statusCode, originalError) {
    super(message);
    this.name = 'NutritionApiError';
    this.statusCode = statusCode;
    this.originalError = originalError;
  }
}

class NutritionApiService {
  constructor() {
    this.cache = new Map();
    this.requestQueue = [];
    this.isProcessingQueue = false;
    // Circuit breaker state
    this.circuitState = {
      isOpen: false,
      failureCount: 0,
      lastFailureTime: null,
      nextAttemptTime: null
    };
  }

  /**
   * Check circuit breaker state
   * @private
   */
  _checkCircuitBreaker() {
    const now = Date.now();
    const { isOpen, nextAttemptTime } = this.circuitState;

    if (isOpen) {
      if (now >= nextAttemptTime) {
        // Circuit should close, reset state
        this.circuitState.isOpen = false;
        this.circuitState.failureCount = 0;
        this.circuitState.lastFailureTime = null;
        this.circuitState.nextAttemptTime = null;
        return false;
      }
      return true; // Circuit is still open
    }

    return false; // Circuit is closed
  }

  /**
   * Record circuit breaker failure
   * @private
   */
  _recordCircuitFailure() {
    const now = Date.now();
    this.circuitState.failureCount++;
    this.circuitState.lastFailureTime = now;

    if (this.circuitState.failureCount >= CONFIG.CIRCUIT_BREAKER_THRESHOLD) {
      this.circuitState.isOpen = true;
      this.circuitState.nextAttemptTime = now + CONFIG.CIRCUIT_BREAKER_TIMEOUT;
      console.warn(`Circuit breaker opened after ${this.circuitState.failureCount} failures`);
    }
  }

  /**
   * Record circuit breaker success
   * @private
   */
  _recordCircuitSuccess() {
    // Reset failure count on success
    this.circuitState.failureCount = 0;
    this.circuitState.lastFailureTime = null;
  }

  /**
   * Make HTTP request with timeout, retry logic, and circuit breaker
   * @private
   */
  async _fetchWithTimeout(url, options = {}) {
    // Check circuit breaker first
    if (this._checkCircuitBreaker()) {
      throw new NutritionApiError(
        'Service temporarily unavailable due to repeated failures. Please try again later.',
        503
      );
    }

    let lastError;
    
    // Exponential backoff retry logic
    for (let attempt = 0; attempt <= CONFIG.MAX_RETRY_ATTEMPTS; attempt++) {
      const controller = new AbortController();
      const timeout = setTimeout(() => controller.abort(), CONFIG.REQUEST_TIMEOUT);

      try {
        const response = await fetch(url, {
          ...options,
          signal: controller.signal
        });

        clearTimeout(timeout);

        if (!response.ok) {
          throw new NutritionApiError(
            `API request failed: ${response.statusText}`,
            response.status
          );
        }

        const result = await response.json();
        
        // Record success and close circuit if it was open
        this._recordCircuitSuccess();
        
        return result;
      } catch (error) {
        clearTimeout(timeout);
        lastError = error;

        // Don't retry on certain errors
        if (error instanceof NutritionApiError && (
          error.statusCode === 401 || // Authentication errors
          error.statusCode === 403 || // Authorization errors
          error.statusCode === 404 || // Not found errors
          error.statusCode === 422    // Validation errors
        )) {
          this._recordCircuitFailure();
          throw error;
        }

        // If this is the last attempt, don't wait
        if (attempt < CONFIG.MAX_RETRY_ATTEMPTS) {
          // Calculate exponential backoff with jitter
          const baseDelay = 1000 * Math.pow(2, attempt);
          const jitter = Math.random() * 0.1 * baseDelay; // Add 10% jitter
          const delay = baseDelay + jitter;
          
          console.warn(`Request failed (attempt ${attempt + 1}), retrying in ${Math.round(delay)}ms:`, error.message);
          await new Promise(resolve => setTimeout(resolve, delay));
        }
      }
    }

    // All retries exhausted, record failure and throw error
    this._recordCircuitFailure();
    
    if (lastError instanceof NutritionApiError) {
      throw lastError;
    }
    
    if (lastError.name === 'AbortError') {
      throw new NutritionApiError('Request timeout', 408, lastError);
    }
    
    throw new NutritionApiError(
      `Network error: ${lastError.message}`,
      0,
      lastError
    );
  }

  /**
   * Get from cache or fetch
   * @private
   */
  async _getCached(key, fetchFn) {
    const cached = this.cache.get(key);
    
    if (cached && Date.now() - cached.timestamp < CONFIG.CACHE_TTL) {
      return cached.data;
    }

    const data = await fetchFn();
    this.cache.set(key, { data, timestamp: Date.now() });
    
    return data;
  }

  /**
   * Validate food name input
   * @private
   */
  _validateFoodName(foodName) {
    if (!foodName || typeof foodName !== 'string') {
      throw new Error('Food name must be a non-empty string');
    }
    if (foodName.trim().length === 0) {
      throw new Error('Food name cannot be empty');
    }
  }

  /**
   * Search for nutrition data (smart routing)
   * @param {string} foodName - Name of the food
   * @param {object} options - Search options
   * @param {string|null} options.barcode - Product barcode
   * @param {string} options.foodType - Type of food (generic, packaged, fresh)
   * @param {number|null} options.portionGrams - Portion size in grams
   * @param {boolean} options.preferMalaysian - Prefer Malaysian databases
   * @returns {Promise<{success: boolean, data: object, message?: string}>} Nutrition data
   */
  async searchNutrition(foodName, options = {}) {
    this._validateFoodName(foodName);

    const {
      barcode = null,
      foodType = 'generic',
      portionGrams = null,
      preferMalaysian = false
    } = options;

    const cacheKey = `nutrition:${foodName}:${JSON.stringify(options)}`;
    
    return this._getCached(cacheKey, async () => {
      const params = new URLSearchParams({
        query: foodName,
        food_type: foodType
      });

      if (barcode) params.append('barcode', barcode);
      if (portionGrams) params.append('portion_grams', portionGrams);
      if (preferMalaysian) params.append('prefer_malaysian', 'true');

      return this._fetchWithTimeout(
        `${API_BASE_URL}/api/food/search-nutrition?${params}`,
        { method: 'GET' } // Changed from POST to GET
      );
    });
  }

  /**
   * Search Malaysian foods specifically
   * @param {string} foodName - Name of the Malaysian food
   * @returns {Promise<{success: boolean, data: object}>} Malaysian food data
   */
  async searchMalaysianFood(foodName) {
    this._validateFoodName(foodName);

    const cacheKey = `malaysian:${foodName}`;
    
    return this._getCached(cacheKey, async () => {
      return this._fetchWithTimeout(
        `${API_BASE_URL}/api/food/malaysian/search/${encodeURIComponent(foodName)}`
      );
    });
  }

  /**
   * Get Malaysian meal recommendations
   * @param {string} mealType - breakfast, lunch, dinner, snack
   * @param {string} dietaryPreference - balanced, low-carb, high-protein, vegetarian
   * @returns {Promise<{success: boolean, data: Array}>} Meal recommendations
   */
  async getMalaysianRecommendations(mealType = 'lunch', dietaryPreference = 'balanced') {
    const validMealTypes = ['breakfast', 'lunch', 'dinner', 'snack'];
    const validDietaryPrefs = ['balanced', 'low-carb', 'high-protein', 'vegetarian'];

    if (!validMealTypes.includes(mealType)) {
      throw new Error(`Invalid meal type. Must be one of: ${validMealTypes.join(', ')}`);
    }
    if (!validDietaryPrefs.includes(dietaryPreference)) {
      throw new Error(`Invalid dietary preference. Must be one of: ${validDietaryPrefs.join(', ')}`);
    }

    const cacheKey = `recommendations:${mealType}:${dietaryPreference}`;
    
    return this._getCached(cacheKey, async () => {
      const params = new URLSearchParams({
        meal_type: mealType,
        dietary_preference: dietaryPreference
      });

      return this._fetchWithTimeout(
        `${API_BASE_URL}/api/food/malaysian/recommendations?${params}`
      );
    });
  }

  /**
   * Search all nutrition databases
   * @param {string} query - Search query
   * @param {number} limit - Maximum results (default: 10)
   * @returns {Promise<{success: boolean, data: object}>} Combined results from all sources
   */
  async searchAllSources(query, limit = CONFIG.DEFAULT_SEARCH_LIMIT) {
    this._validateFoodName(query);

    if (typeof limit !== 'number' || limit < 1 || limit > 100) {
      throw new Error('Limit must be a number between 1 and 100');
    }

    const cacheKey = `all-sources:${query}:${limit}`;
    
    return this._getCached(cacheKey, async () => {
      return this._fetchWithTimeout(
        `${API_BASE_URL}/api/food/search-all/${encodeURIComponent(query)}?limit=${limit}`
      );
    });
  }

  /**
   * Lookup product by barcode
   * @param {string} barcode - Product barcode
   * @returns {Promise<{success: boolean, data: object}>} Product information
   */
  async lookupBarcode(barcode) {
    if (!barcode || typeof barcode !== 'string') {
      throw new Error('Barcode must be a non-empty string');
    }

    const cacheKey = `barcode:${barcode}`;
    
    return this._getCached(cacheKey, async () => {
      return this._fetchWithTimeout(
        `${API_BASE_URL}/api/food/barcode/${barcode}`
      );
    });
  }

  /**
   * Enhance a single food item with nutrition data
   * @private
   */
  async _enhanceSingleFood(food) {
    try {
      // Prioritize Malaysian food search
      const malaysianResult = await this.searchMalaysianFood(food.name);

      if (malaysianResult?.success && malaysianResult?.data) {
        return {
          ...food,
          nutrition: malaysianResult.data.nutrition,
          source: malaysianResult.data.source,
          halal: malaysianResult.data.halal,
          spice_level: malaysianResult.data.spice_level,
          name_malay: malaysianResult.data.name_malay,
          enhanced: true,
          country: 'Malaysia',
        };
      }

      // Fallback to international search
      const internationalResult = await this.searchNutrition(food.name, {
        foodType: food.category || 'generic',
        portionGrams: food.estimated_portion_grams || 100,
      });

      if (internationalResult?.success && internationalResult?.data) {
        return {
          ...food,
          nutrition: internationalResult.data.nutrition,
          source: internationalResult.data.source,
          enhanced: true,
        };
      }

      return { ...food, enhanced: false };
    } catch (error) {
      console.warn(`Failed to enhance ${food.name}:`, error.message);
      return { ...food, enhanced: false, enhancementError: error.message };
    }
  }

  /**
   * Enhance detected foods with nutrition data from APIs
   * @param {Array<{name: string, category?: string, estimated_portion_grams?: number}>} detectedFoods - Foods detected by AI
   * @returns {Promise<Array>} Enhanced foods with nutrition data
   */
  async enhanceFoodsWithNutrition(detectedFoods) {
    if (!Array.isArray(detectedFoods)) {
      throw new Error('detectedFoods must be an array');
    }

    if (detectedFoods.length === 0) {
      return [];
    }

    // Process all foods in parallel with error handling per item
    const enhanced = await Promise.allSettled(
      detectedFoods.map(food => this._enhanceSingleFood(food))
    );

    // Extract successful results, keep original food for failures
    return enhanced.map((result, index) => {
      if (result.status === 'fulfilled') {
        return result.value;
      }
      console.error(`Failed to enhance food at index ${index}:`, result.reason);
      return { ...detectedFoods[index], enhanced: false };
    });
  }

  /**
   * Check if food name is Malaysian
   * @param {string} foodName - Food name to check
   * @returns {boolean} True if likely Malaysian food
   */
  isMalaysianFood(foodName) {
    if (!foodName || typeof foodName !== 'string') {
      return false;
    }

    const nameLower = foodName.toLowerCase();
    return MALAYSIAN_KEYWORDS.some(keyword => nameLower.includes(keyword));
  }

  /**
   * Clear the cache (useful for testing or manual refresh)
   */
  clearCache() {
    this.cache.clear();
  }

  /**
   * Get cache statistics
   * @returns {{size: number, keys: Array<string>}}
   */
  getCacheStats() {
    return {
      size: this.cache.size,
      keys: Array.from(this.cache.keys())
    };
  }
}

export default new NutritionApiService();

