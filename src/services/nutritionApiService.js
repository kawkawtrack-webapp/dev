/**
 * Nutrition API Service
 * Integrates with backend nutrition APIs (Malaysian + International)
 */

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

// Configuration constants
const CONFIG = {
  REQUEST_TIMEOUT: 30000, // 30 seconds
  DEFAULT_SEARCH_LIMIT: 10,
  CACHE_TTL: 5 * 60 * 1000, // 5 minutes
  MAX_RETRY_ATTEMPTS: 2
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
  }

  /**
   * Make HTTP request with timeout and error handling
   * @private
   */
  async _fetchWithTimeout(url, options = {}) {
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

      return await response.json();
    } catch (error) {
      clearTimeout(timeout);
      
      if (error.name === 'AbortError') {
        throw new NutritionApiError('Request timeout', 408, error);
      }
      
      if (error instanceof NutritionApiError) {
        throw error;
      }
      
      throw new NutritionApiError(
        `Network error: ${error.message}`,
        0,
        error
      );
    }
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

      return await this._fetchWithTimeout(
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
      return await this._fetchWithTimeout(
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

      return await this._fetchWithTimeout(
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
      return await this._fetchWithTimeout(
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
      return await this._fetchWithTimeout(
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
