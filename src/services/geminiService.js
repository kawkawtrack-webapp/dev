/**
 * KawKaw Track - Gemini AI Service (Frontend)
 * Provides integration with Google Gemini AI for AI-powered features in React
 */

import { GoogleGenerativeAI } from "@google/generative-ai";

// Configuration from environment variables
const GEMINI_API_KEY = import.meta.env.VITE_GEMINI_API_KEY;
const GEMINI_MODEL =
  import.meta.env.VITE_GEMINI_MODEL || "gemini-2.0-flash";

// Import logger if available
let logger;
try {
  // Use dynamic import for logger
  import("../utils/logger").then(loggerModule => {
    logger = loggerModule.default;
  }).catch(() => {
    // Fallback already set below
  });
} catch (e) {
  // Fallback to console if logger not available
}

// Set fallback logger immediately
logger = {
  info: console.log,
  error: console.error,
  warn: console.warn,
  debug: console.log,
};

class GeminiService {
  constructor() {
    this.apiKey = GEMINI_API_KEY;
    this.model = GEMINI_MODEL;
    this.timeout = 60000; // 60 seconds timeout
    this.requestCount = 0;
    this.rateLimit = 100; // requests per hour
    this.rateLimitReset = Date.now() + 3600000; // 1 hour from now
    this.maxRetries = 3; // Maximum retry attempts
    this.retryDelay = 1000; // Initial retry delay in milliseconds

    if (!this.apiKey) {
      logger.error("CRITICAL: Gemini API key is missing. Please set VITE_GEMINI_API_KEY in your .env file.");
      this.genAI = null;
    } else {
      try {
        this.genAI = new GoogleGenerativeAI(this.apiKey);
        logger.info(`Gemini service initialized with model: ${this.model}`);
      } catch (e) {
        logger.error("CRITICAL: Failed to initialize Gemini AI. Check your API key and network.", e);
        this.genAI = null;
      }
    }
  }

  /**
   * Check if rate limit has been exceeded
   */
  _checkRateLimit() {
    const now = Date.now();

    // Reset counter every hour
    if (now > this.rateLimitReset) {
      this.requestCount = 0;
      this.rateLimitReset = now + 3600000;
    }

    if (this.requestCount >= this.rateLimit) {
      throw new Error("Rate limit exceeded. Please try again later.");
    }

    this.requestCount++;
  }

  /**
   * Get generative model instance
   */
  _getModel(config = {}) {
    if (!this.genAI) {
      throw new Error("Gemini AI not initialized. API key missing.");
    }

    return this.genAI.getGenerativeModel({
      model: this.model,
      generationConfig: {
        maxOutputTokens: config.maxTokens || 2000,
        temperature: config.temperature !== undefined ? config.temperature : 0.7,
        topP: 0.8,
        topK: 40,
      },
      safetySettings: [
        {
          category: "HARM_CATEGORY_HARASSMENT",
          threshold: "BLOCK_MEDIUM_AND_ABOVE",
        },
        {
          category: "HARM_CATEGORY_HATE_SPEECH",
          threshold: "BLOCK_MEDIUM_AND_ABOVE",
        },
        {
          category: "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          threshold: "BLOCK_MEDIUM_AND_ABOVE",
        },
        {
          category: "HARM_CATEGORY_DANGEROUS_CONTENT",
          threshold: "BLOCK_MEDIUM_AND_ABOVE",
        },
      ],
    });
  }

  /**
   * Make request to Gemini API with timeout and retry logic
   */
  async _makeRequest(prompt, options = {}) {
    this._checkRateLimit();

    const model = this._getModel(options);
    const startTime = Date.now();
    let lastError;

    // Exponential backoff retry logic
    for (let attempt = 0; attempt <= this.maxRetries; attempt++) {
      try {
        // Create timeout promise
        const timeoutPromise = new Promise((_, reject) => {
          setTimeout(() => reject(new Error('Request timeout')), this.timeout);
        });

        // Race between API call and timeout
        const result = await Promise.race([
          model.generateContent(prompt),
          timeoutPromise
        ]);

        const response = await result.response;
        const text = response.text();

        const duration = Date.now() - startTime;
        logger.info(`Gemini request completed in ${duration}ms (attempt ${attempt + 1})`);

        return text;
      } catch (error) {
        lastError = error;
        logger.error(`Gemini API error (attempt ${attempt + 1}):`, error);

        // Don't retry on certain errors
        if (error.message && (
          error.message.includes('403') || // Authentication errors
          error.message.includes('401') || // Authorization errors
          error.message.includes('SAFETY') || // Safety filter errors
          error.message.includes('Invalid') // Invalid request errors
        )) {
          break;
        }

        // If this is the last attempt, don't wait
        if (attempt < this.maxRetries) {
          // Calculate exponential backoff with jitter
          const baseDelay = this.retryDelay * Math.pow(2, attempt);
          const jitter = Math.random() * 0.1 * baseDelay; // Add 10% jitter
          const delay = baseDelay + jitter;
          
          logger.info(`Retrying in ${Math.round(delay)}ms...`);
          await new Promise(resolve => setTimeout(resolve, delay));
        }
      }
    }

    // All retries exhausted, throw the last error
    throw this._handleError(lastError);
  }

  /**
   * Handle API errors with improved error messages
   */
  _handleError(error) {
    if (error.message && error.message.includes("Request timeout")) {
      return new Error(
        "The request timed out. Please try again with a smaller request or check your internet connection."
      );
    } else if (error.message && error.message.includes("403")) {
      return new Error(
        "Authentication error. Please check your Gemini API key."
      );
    } else if (error.message && error.message.includes("429")) {
      return new Error(
        "Rate limit exceeded. Please try again later."
      );
    } else if (error.message && error.message.includes("SAFETY")) {
      return new Error(
        "Content blocked by safety filters. Please rephrase your request."
      );
    } else if (error.message && error.message.includes("503")) {
      return new Error(
        "Service temporarily unavailable. Please try again in a few minutes."
      );
    } else if (error.message && error.message.includes("502") || error.message && error.message.includes("504")) {
      return new Error(
        "Server error occurred. Please try again later."
      );
    } else if (error.message && error.message.includes("NetworkError") || error.message && error.message.includes("Failed to fetch")) {
      return new Error(
        "Network connection failed. Please check your internet connection and try again."
      );
    } else {
      return new Error(
        `API request failed: ${error.message || "Unknown error occurred. Please try again."}`
      );
    }
  }

  /**
   * Generate chat completion
   */
  async chatCompletion(
    userMessage,
    systemPrompt = null,
    conversationHistory = null,
    options = {}
  ) {
    let fullPrompt = "";

    // Add system prompt if provided
    if (systemPrompt) {
      fullPrompt += `System Instructions: ${systemPrompt}\n\n`;
    }

    // Add conversation history if provided
    if (conversationHistory && conversationHistory.length > 0) {
      conversationHistory.forEach((msg) => {
        const role = msg.role === "user" ? "User" : "Assistant";
        fullPrompt += `${role}: ${msg.content}\n\n`;
      });
    }

    // Add current user message
    fullPrompt += `User: ${userMessage}\n\nAssistant:`;

    try {
      const response = await this._makeRequest(fullPrompt, options);
      return response;
    } catch (error) {
      logger.error("Chat completion error:", error);
      throw error;
    }
  }

  /**
   * Analyze meal and provide nutritional insights
   */
  async analyzeMeal(mealDescription, userContext = null) {
    const systemPrompt = `You are a professional nutritionist and dietitian AI assistant.
Analyze meals and provide detailed nutritional information, calorie estimates,
macronutrient breakdown, and health recommendations. Be accurate and helpful.`;

    let contextInfo = "";
    if (userContext) {
      contextInfo = `\n\nUser Context:\n${JSON.stringify(userContext, null, 2)}`;
    }

    const userMessage = `Analyze this meal and provide nutritional information:

Meal: ${mealDescription}
${contextInfo}

Please provide:
1. Estimated calories
2. Macronutrient breakdown (protein, carbs, fats in grams)
3. Key vitamins and minerals
4. Health rating (1-10)
5. Recommendations or suggestions

Format the response as a structured JSON object with these keys:
- calories (number)
- protein (number in grams)
- carbs (number in grams)
- fats (number in grams)
- vitamins (array of strings)
- minerals (array of strings)
- healthRating (number 1-10)
- recommendations (string)`;

    try {
      const response = await this.chatCompletion(
        userMessage,
        systemPrompt,
        null,
        { temperature: 0.3, maxTokens: 1500 }
      );

      // Try to parse as JSON
      try {
        // Extract JSON from response if it's wrapped in markdown code blocks
        let jsonText = response;
        if (response.includes("```json")) {
          jsonText = response.split("```json")[1].split("```")[0].trim();
        } else if (response.includes("```")) {
          jsonText = response.split("```")[1].split("```")[0].trim();
        }

        const analysis = JSON.parse(jsonText);
        return analysis;
      } catch {
        // If not JSON, structure the text response
        logger.warn("Could not parse meal analysis as JSON, returning text");

        // Try to extract values from text
        const calories = this._extractCalories(response);
        const macros = this._extractMacros(response);
        const rating = this._extractRating(response);

        return {
          raw_analysis: response,
          calories: calories,
          protein: macros.protein,
          carbs: macros.carbs,
          fats: macros.fats,
          healthRating: rating,
          recommendations: response,
        };
      }
    } catch (error) {
      logger.error("Meal analysis error:", error);
      throw error;
    }
  }

  /**
   * Provide personalized health coaching advice
   */
  async healthCoaching(userQuery, userProfile = null, healthData = null) {
    const systemPrompt = `You are KawKaw, a friendly and knowledgeable health and wellness AI coach.
You provide personalized advice on nutrition, exercise, mental health, and lifestyle.
Always be supportive, evidence-based, and encouraging. Include disclaimers when appropriate.`;

    const context = [];
    if (userProfile) {
      context.push(`User Profile: ${JSON.stringify(userProfile, null, 2)}`);
    }
    if (healthData) {
      context.push(
        `Recent Health Data: ${JSON.stringify(healthData, null, 2)}`
      );
    }

    let fullQuery = userQuery;
    if (context.length > 0) {
      fullQuery = `${userQuery}\n\nContext:\n${context.join("\n")}`;
    }

    try {
      const response = await this.chatCompletion(
        fullQuery,
        systemPrompt,
        null,
        { temperature: 0.7 }
      );
      return response;
    } catch (error) {
      logger.error("Health coaching error:", error);
      throw error;
    }
  }

  /**
   * Generate personalized meal plan
   */
  async generateMealPlan(
    dietaryPreferences,
    calorieTarget,
    numDays = 7,
    restrictions = null
  ) {
    const systemPrompt = `You are an expert meal planning nutritionist.
Create balanced, delicious, and practical meal plans based on user preferences and goals.`;

    const userMessage = `Create a ${numDays}-day meal plan with the following requirements:

Dietary Preferences: ${dietaryPreferences.join(", ")}
Daily Calorie Target: ${calorieTarget} calories
Restrictions: ${restrictions ? restrictions.join(", ") : "None"}

For each day, provide:
- Breakfast (with estimated calories)
- Lunch (with estimated calories)
- Dinner (with estimated calories)
- Snacks if needed (with estimated calories)

Include estimated macros (protein, carbs, fats) for each meal.
Format the response as a clear, structured plan.`;

    try {
      const response = await this.chatCompletion(
        userMessage,
        systemPrompt,
        null,
        { temperature: 0.8, maxTokens: 2000 }
      );

      // Try to structure the response
      return {
        plan: response,
        days: numDays,
        calorieTarget: calorieTarget,
        preferences: dietaryPreferences,
      };
    } catch (error) {
      logger.error("Meal plan generation error:", error);
      throw error;
    }
  }

  /**
   * Analyze emotions in text
   */
  async analyzeEmotions(text, context = null) {
    const systemPrompt = `You are an empathetic AI that analyzes emotional content in text.
Identify emotions, sentiment, and provide supportive feedback.`;

    const userMessage = `Analyze the emotional content of this text:

"${text}"
${context ? `Context: ${context}` : ""}

Provide:
1. Primary emotion (e.g., happy, sad, anxious, angry, neutral)
2. Sentiment score (-1 to 1, where -1 is very negative and 1 is very positive)
3. Emotional intensity (1-10)
4. Supportive response

Format as JSON with keys: primaryEmotion, sentiment, intensity, supportiveResponse`;

    try {
      const response = await this.chatCompletion(
        userMessage,
        systemPrompt,
        null,
        { temperature: 0.5 }
      );

      try {
        // Extract JSON from response
        let jsonText = response;
        if (response.includes("```json")) {
          jsonText = response.split("```json")[1].split("```")[0].trim();
        } else if (response.includes("```")) {
          jsonText = response.split("```")[1].split("```")[0].trim();
        }

        const analysis = JSON.parse(jsonText);
        return analysis;
      } catch {
        logger.warn("Could not parse emotion analysis as JSON");
        return {
          raw_analysis: response,
          primaryEmotion: "neutral",
          sentiment: 0,
          intensity: 5,
          supportiveResponse: response,
        };
      }
    } catch (error) {
      logger.error("Emotion analysis error:", error);
      throw error;
    }
  }

  /**
   * Suggest recipes based on ingredients
   */
  async suggestRecipes(
    ingredients,
    dietaryRestrictions = null,
    preferences = null
  ) {
    const systemPrompt = `You are a creative chef and recipe developer.
Suggest delicious, practical recipes based on available ingredients and dietary needs.`;

    const userMessage = `Suggest recipes using these ingredients:

Ingredients: ${ingredients.join(", ")}
${dietaryRestrictions ? `Dietary Restrictions: ${dietaryRestrictions.join(", ")}` : ""}
${preferences ? `Preferences: ${preferences.join(", ")}` : ""}

Provide 3-5 recipe suggestions with:
- Recipe name
- Brief description
- Estimated prep time
- Difficulty level
- Estimated calories per serving`;

    try {
      const response = await this.chatCompletion(
        userMessage,
        systemPrompt,
        null,
        { temperature: 0.9, maxTokens: 1500 }
      );
      return response;
    } catch (error) {
      logger.error("Recipe suggestion error:", error);
      throw error;
    }
  }

  /**
   * Get usage statistics
   */
  getUsageStats() {
    return {
      requestsMade: this.requestCount,
      rateLimit: this.rateLimit,
      rateLimitReset: new Date(this.rateLimitReset).toISOString(),
      model: this.model,
    };
  }

  /**
   * Helper: Extract calories from text
   */
  _extractCalories(text) {
    const match = text.match(/(\d+)\s*(calories|kcal|cal)/i);
    return match ? parseInt(match[1]) : null;
  }

  /**
   * Helper: Extract macros from text
   */
  _extractMacros(text) {
    const proteinMatch = text.match(/protein[:\s]+(\d+)/i);
    const carbsMatch = text.match(/carb(?:ohydrate)?s?[:\s]+(\d+)/i);
    const fatsMatch = text.match(/fats?[:\s]+(\d+)/i);

    return {
      protein: proteinMatch ? parseInt(proteinMatch[1]) : null,
      carbs: carbsMatch ? parseInt(carbsMatch[1]) : null,
      fats: fatsMatch ? parseInt(fatsMatch[1]) : null,
    };
  }

  /**
   * Helper: Extract health rating from text
   */
  _extractRating(text) {
    const match = text.match(/(?:rating|score)[:\s]+(\d+)(?:\/10)?/i);
    return match ? parseInt(match[1]) : null;
  }
}

// Create singleton instance
const geminiService = new GeminiService();

// Export convenience functions
export const chat = (message, systemPrompt, history, options) =>
  geminiService.chatCompletion(message, systemPrompt, history, options);

export const analyzeMeal = (description, imageUrl, context) =>
  geminiService.analyzeMeal(description, imageUrl, context);

export const getHealthAdvice = (query, profile, healthData) =>
  geminiService.healthCoaching(query, profile, healthData);

export const generateMealPlan = (preferences, calories, days, restrictions) =>
  geminiService.generateMealPlan(preferences, calories, days, restrictions);

export const analyzeEmotions = (text, context) =>
  geminiService.analyzeEmotions(text, context);

export const suggestRecipes = (ingredients, restrictions, preferences) =>
  geminiService.suggestRecipes(ingredients, restrictions, preferences);

export const getUsageStats = () => geminiService.getUsageStats();

export default geminiService;


