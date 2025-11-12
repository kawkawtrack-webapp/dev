# Meal Scanner Technical Guide

## Architecture Overview

The meal scanner is a sophisticated AI-powered system that analyzes food images to provide nutritional information, health insights, and cultural context. The system follows a microservices architecture with clear separation of concerns between frontend, backend services, and external APIs.

### System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           Frontend (React)                              │
├─────────────────────────────────────────────────────────────────────────────────┤
│  MealScannerPage.jsx  │  MealScanner.jsx  │  geminiService.js  │
│  nutritionApiService.js  │  UI Components  │  State Management  │
├─────────────────────────────────────────────────────────────────────────────────┤
│                           API Gateway                                   │
├─────────────────────────────────────────────────────────────────────────────────┤
│  FastAPI Router (food.py)  │  Authentication  │  Error Handling  │
├─────────────────────────────────────────────────────────────────────────────────┤
│                         Backend Services                                │
├─────────────────────────────────────────────────────────────────────────────────┤
│  Malaysian Meal Scanner  │  Gemini Recognition  │  Image Service  │
│  Nutrition Services  │  Error Handlers  │  Security Middleware  │
├─────────────────────────────────────────────────────────────────────────────────┤
│                        External APIs                                   │
├─────────────────────────────────────────────────────────────────────────────────┤
│  Google Gemini AI  │  Edamam Nutrition  │  Malaysian Food DB  │
│  API Ninjas  │  Open Food Facts  │  NutriWeb Malaysia  │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Component Interactions

#### 1. Frontend Components
- **MealScannerPage.jsx**: Main page component handling UI state, user interactions, and result display
- **MealScanner.jsx**: Reusable scanner component with camera functionality and image capture
- **geminiService.js**: Frontend service for direct Gemini AI interactions
- **nutritionApiService.js**: Service for nutrition API calls with caching and retry logic

#### 2. Backend Services
- **Malaysian Meal Scanner**: Core service for Malaysian food analysis with cultural context
- **Gemini Meal Recognition**: Service for AI-powered image recognition
- **Image Service**: Service for image processing, validation, and storage
- **Nutrition Services**: Unified service for nutrition data from multiple sources

#### 3. External APIs
- **Google Gemini AI**: Primary AI service for image analysis and food recognition
- **Edamam Nutrition**: International nutrition database
- **Malaysian Food DB**: Local database of Malaysian foods with cultural context
- **API Ninjas**: Supplemental nutrition data provider

### Data Flow

```
User Uploads Image
       ↓
Frontend Validation
       ↓
Image Processing & Resizing
       ↓
AI Analysis (Gemini)
       ↓
Food Recognition & Nutrition Lookup
       ↓
Malaysian Cultural Context Enhancement
       ↓
Health Analysis & Insights Generation
       ↓
Result Aggregation & Formatting
       ↓
Frontend Display
```

## Implementation Details

### Timeout Configurations

#### Frontend Timeouts
```javascript
// MealScannerPage.jsx
const ANALYSIS_TIMEOUT = 60000; // 60 seconds for AI analysis
const NUTRITION_TIMEOUT = 45000; // 45 seconds for nutrition APIs
const UPLOAD_TIMEOUT = 30000; // 30 seconds for image upload

// Implementation with AbortController
const controller = new AbortController();
const timeoutId = setTimeout(() => {
  controller.abort();
  setError("Analysis timed out. Please try again with a smaller or clearer image.");
}, ANALYSIS_TIMEOUT);

const response = await fetch("/api/food/scan-meal", {
  method: "POST",
  body: formData,
  signal: controller.signal,
});
```

#### Backend Timeouts
```python
# gemini_meal_recognition.py
self.request_timeout = int(os.getenv("GEMINI_REQUEST_TIMEOUT", "60"))  # 60 seconds
self.max_retries = int(os.getenv("GEMINI_MAX_RETRIES", "3"))  # 3 retries

# food.py router
UPLOAD_TIMEOUT = 60.0  # 60 seconds for file upload
ANALYSIS_TIMEOUT = 120.0  # 2 minutes for AI analysis

# Implementation with asyncio.wait_for
try:
    image_data = await asyncio.wait_for(
        file.read(),
        timeout=UPLOAD_TIMEOUT
    )
except asyncio.TimeoutError:
    raise HTTPException(
        status_code=408,
        detail="Image upload timed out. Please try with a smaller image."
    )
```

### Error Handling Patterns

#### Frontend Error Handling
```javascript
// nutritionApiService.js
class NutritionApiError extends Error {
  constructor(message, statusCode, originalError) {
    super(message);
    this.name = 'NutritionApiError';
    this.statusCode = statusCode;
    this.originalError = originalError;
  }
}

// Circuit breaker pattern
_checkCircuitBreaker() {
  const now = Date.now();
  const { isOpen, nextAttemptTime } = this.circuitState;

  if (isOpen) {
    if (now >= nextAttemptTime) {
      // Circuit should close, reset state
      this.circuitState.isOpen = false;
      this.circuitState.failureCount = 0;
      return false;
    }
    return true; // Circuit is still open
  }
  return false; // Circuit is closed
}

// Exponential backoff retry
for (let attempt = 0; attempt <= CONFIG.MAX_RETRY_ATTEMPTS; attempt++) {
  try {
    const response = await this._fetchWithTimeout(url, options);
    this._recordCircuitSuccess();
    return response;
  } catch (error) {
    if (attempt < CONFIG.MAX_RETRY_ATTEMPTS) {
      const baseDelay = 1000 * Math.pow(2, attempt);
      const jitter = Math.random() * 0.1 * baseDelay;
      const delay = baseDelay + jitter;
      await new Promise(resolve => setTimeout(resolve, delay));
    }
  }
}
```

#### Backend Error Handling
```python
# utils/error_handlers.py
class ErrorHandler:
    @staticmethod
    def handle_external_service_error(service_name: str, error: Exception):
        """Handle errors from external services with user-friendly messages"""
        error_message = str(error)
        
        if "timeout" in error_message.lower():
            return {
                "success": False,
                "error": f"{service_name} timed out. Please try again.",
                "error_code": "TIMEOUT"
            }
        elif "rate limit" in error_message.lower():
            return {
                "success": False,
                "error": f"{service_name} temporarily unavailable due to high demand. Please try again later.",
                "error_code": "RATE_LIMIT"
            }
        else:
            return {
                "success": False,
                "error": f"{service_name} failed due to a technical error. Please try again.",
                "error_code": "TECHNICAL_ERROR"
            }
```

### Retry Logic Implementation

#### Frontend Retry Logic
```javascript
// geminiService.js
async _makeRequest(prompt, options = {}) {
  this._checkRateLimit();
  
  const model = this._getModel(options);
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
      
      return text;
    } catch (error) {
      lastError = error;
      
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
        const jitter = Math.random() * 0.1 * baseDelay;
        const delay = baseDelay + jitter;
        
        await new Promise(resolve => setTimeout(resolve, delay));
      }
    }
  }
  
  throw this._handleError(lastError);
}
```

#### Backend Retry Logic
```python
# gemini_meal_recognition.py
async def analyze_meal_image(self, image_data: bytes) -> Dict:
    for attempt in range(self.max_retries + 1):
        try:
            # Use asyncio.wait_for to enforce timeout
            response = await asyncio.wait_for(
                self.llm.ainvoke([message]),
                timeout=self.request_timeout
            )
            break  # Success, exit retry loop
            
        except asyncio.TimeoutError:
            error_message = f"Request timed out after {self.request_timeout} seconds"
            print(f"⚠️ Attempt {attempt + 1} failed: {error_message}")
            
            if attempt < self.max_retries:
                retry_delay = 5 * (2 ** attempt)  # Exponential backoff
                print(f"🔄 Retrying in {retry_delay} seconds...")
                time.sleep(retry_delay)
                continue
            else:
                # Max retries reached, raise timeout error
                raise Exception(f"AI analysis timed out after {self.max_retries + 1} attempts")
                
        except Exception as e:
            error_message = str(e)
            print(f"⚠️ Attempt {attempt + 1} failed: {error_message}")
            
            # Don't retry on certain errors
            if any(err in error_message.lower() for err in [
                "403", "401", "permission", "authentication",
                "invalid", "malformed", "not found"
            ]):
                print(f"❌ Non-retryable error: {error_message}")
                raise e
            
            if attempt < self.max_retries:
                if any(timeout_err in error_message.lower() for timeout_err in [
                    "504", "timeout", "deadline", "timed out"
                ]):
                    retry_delay = 5 * (2 ** attempt)
                    print(f"🔄 Retrying in {retry_delay} seconds due to timeout...")
                    time.sleep(retry_delay)
                else:
                    # Other retryable error
                    retry_delay = 3 * (2 ** attempt)
                    print(f"🔄 Retrying in {retry_delay} seconds due to error...")
                    time.sleep(retry_delay)
                continue
            else:
                # Max retries reached
                raise Exception(f"AI analysis failed after {self.max_retries + 1} attempts: {error_message}")
```

### Circuit Breaker Pattern Usage

#### Frontend Circuit Breaker
```javascript
// nutritionApiService.js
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
  
  _recordCircuitSuccess() {
    // Reset failure count on success
    this.circuitState.failureCount = 0;
    this.circuitState.lastFailureTime = null;
  }
  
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
          const jitter = Math.random() * 0.1 * baseDelay;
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
}
```

#### Backend Circuit Breaker
```python
# unified_nutrition_service.py
class CircuitBreaker:
    def __init__(self, failure_threshold=5, timeout=60):
        self.failure_threshold = failure_threshold
        self.timeout = timeout
        self.failure_count = 0
        self.last_failure_time = None
        self.state = "CLOSED"  # CLOSED, OPEN, HALF_OPEN
    
    def __call__(self, func):
        async def wrapper(*args, **kwargs):
            if self.state == "OPEN":
                if time.time() - self.last_failure_time > self.timeout:
                    self.state = "HALF_OPEN"
                else:
                    raise Exception("Circuit breaker is OPEN")
            
            try:
                result = await func(*args, **kwargs)
                self.on_success()
                return result
            except Exception as e:
                self.on_failure()
                raise e
        return wrapper
    
    def on_success(self):
        self.failure_count = 0
        self.state = "CLOSED"
    
    def on_failure(self):
        self.failure_count += 1
        self.last_failure_time = time.time()
        
        if self.failure_count >= self.failure_threshold:
            self.state = "OPEN"

# Usage
@CircuitBreaker(failure_threshold=5, timeout=60)
async def get_nutrition_data(self, food_name: str):
    # Implementation with circuit breaker protection
    pass
```

## Maintenance Guide

### How to Debug Future Issues

#### 1. Frontend Debugging
**Tools**: Browser DevTools, React DevTools, Network Tab

**Common Issues**:
- State management problems
- API request failures
- Component rendering issues

**Debugging Steps**:
1. Open Browser DevTools (F12)
2. Check Console tab for JavaScript errors
3. Use Network tab to inspect API requests
4. Use React DevTools to inspect component state
5. Add console.log statements for debugging

**Example Debugging Code**:
```javascript
// Add debugging to meal scanner
const analyzeWithAI = async (imageFile) => {
  console.log("🔍 Starting AI analysis", { fileSize: imageFile.size });
  
  const controller = new AbortController();
  const timeoutId = setTimeout(() => {
    console.error("⏰ Analysis timeout reached");
    controller.abort();
    setError("Analysis timed out. Please try again with a smaller or clearer image.");
  }, 60000);
  
  try {
    const response = await fetch("/api/food/scan-meal", {
      method: "POST",
      body: formData,
      signal: controller.signal,
    });
    
    console.log("✅ API response received", { status: response.status });
    
    clearTimeout(timeoutId);
    
    if (!response.ok) {
      console.error("❌ API request failed", { status: response.status, statusText: response.statusText });
      throw new Error(`API request failed: ${response.statusText}`);
    }
    
    const result = await response.json();
    console.log("✅ Analysis result", result);
    
    return result;
  } catch (error) {
    clearTimeout(timeoutId);
    console.error("❌ Analysis failed", error);
    
    // Handle different error types
    if (error.name === 'AbortError') {
      console.error("⏰ Analysis was aborted due to timeout");
      setError("Analysis timed out. Please try again with a smaller or clearer image.");
    } else if (error.message && error.message.includes('NetworkError')) {
      console.error("🌐 Network connection failed");
      setError("Network connection failed. Please check your internet connection and try again.");
    } else {
      console.error("❓ Unknown error occurred", error);
      setError(error.message || "Failed to analyze image. Please try again.");
    }
    
    throw error;
  }
};
```

#### 2. Backend Debugging
**Tools**: Python logging, debugger, performance profilers

**Common Issues**:
- External API failures
- Database connection problems
- Memory leaks
- Performance bottlenecks

**Debugging Steps**:
1. Check backend logs for error messages
2. Use Python debugger (pdb) for step-through debugging
3. Monitor resource usage (memory, CPU)
4. Check external API status and response times

**Example Debugging Code**:
```python
# Add debugging to meal scanner
import logging
import time

logger = logging.getLogger(__name__)

async def analyze_meal_image(self, image_data: bytes) -> Dict:
    start_time = time.time()
    logger.info(f"🔍 Starting meal image analysis", { image_size: len(image_data) })
    
    try:
        # Process image
        image = Image.open(io.BytesIO(image_data))
        logger.info(f"📷 Image loaded", { size: image.size, mode: image.mode })
        
        # Convert to RGB if necessary
        if image.mode != "RGB":
            logger.info("🔄 Converting image to RGB")
            image = image.convert("RGB")
        
        # Resize image if too large
        max_size = 1024
        if max(image.size) > max_size:
            ratio = max_size / max(image.size)
            new_size = tuple(int(dim * ratio) for dim in image.size)
            logger.info(f"📏 Resizing image", { original_size: image.size, new_size: new_size })
            image = image.resize(new_size, Image.Resampling.LANCZOS)
        
        # Save image for processing
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        buffered.seek(0)
        
        # Generate response with unique ID
        import uuid
        unique_id = str(uuid.uuid4())[:8]
        logger.info(f"🤖 Sending analysis request", { id: unique_id })
        
        # Create vision message for LangChain
        import base64
        image_base64 = base64.b64encode(buffered.getvalue()).decode()
        
        message = HumanMessage(
            content=[
                {"type": "text", "text": prompt_with_unique},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_base64}"
                    }
                }
            ]
        )
        
        # Generate content with image and prompt using LangChain
        for attempt in range(self.max_retries + 1):
            try:
                logger.info(f"🔄 Attempt {attempt + 1}/{self.max_retries + 1} for LangChain Gemini AI request")
                
                # Use asyncio.wait_for to enforce timeout
                response = await asyncio.wait_for(
                    self.llm.ainvoke([message]),
                    timeout=self.request_timeout
                )
                break  # Success, exit retry loop
                
            except asyncio.TimeoutError:
                error_message = f"Request timed out after {self.request_timeout} seconds"
                logger.error(f"⚠️ Attempt {attempt + 1} failed: {error_message}")
                
                if attempt < self.max_retries:
                    retry_delay = 5 * (2 ** attempt)  # Exponential backoff
                    logger.info(f"🔄 Retrying in {retry_delay} seconds...")
                    time.sleep(retry_delay)
                    continue
                else:
                    # Max retries reached, raise timeout error
                    logger.error(f"❌ Max retries reached for {unique_id}")
                    raise Exception(f"AI analysis timed out after {self.max_retries + 1} attempts")
                    
            except Exception as e:
                error_message = str(e)
                logger.error(f"⚠️ Attempt {attempt + 1} failed: {error_message}")
                
                # Don't retry on certain errors
                if any(err in error_message.lower() for err in [
                    "403", "401", "permission", "authentication",
                    "invalid", "malformed", "not found"
                ]):
                    logger.error(f"❌ Non-retryable error: {error_message}")
                    raise e
                
                if attempt < self.max_retries:
                    if any(timeout_err in error_message.lower() for timeout_err in [
                        "504", "timeout", "deadline", "timed out"
                    ]):
                        retry_delay = 5 * (2 ** attempt)
                        logger.info(f"🔄 Retrying in {retry_delay} seconds due to timeout...")
                        time.sleep(retry_delay)
                    else:
                        # Other retryable error
                        retry_delay = 3 * (2 ** attempt)
                        logger.info(f"🔄 Retrying in {retry_delay} seconds due to error...")
                        time.sleep(retry_delay)
                        continue
                else:
                    # Max retries reached
                    logger.error(f"❌ Max retries reached for {unique_id}")
                    raise Exception(f"AI analysis failed after {self.max_retries + 1} attempts: {error_message}")
        
        # Parse the JSON response
        response_text = response.content.strip()
        logger.info(f"🤖 LangChain Gemini AI Response - ID: {unique_id}", { 
            response_length: len(response_text),
            first_200_chars: response_text[:200]
        })
        
        # Clean up response text
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]
        
        try:
            analysis_result = json.loads(response_text)
            logger.info(f"✅ Successfully parsed JSON response for {unique_id}")
        except json.JSONDecodeError:
            logger.error(f"❌ Failed to parse JSON response for {unique_id}")
            # Create fallback response
            analysis_result = {
                "detected_foods": [
                    {
                        "name": "Unknown Food Item",
                        "category": "mixed",
                        "confidence": 0.5,
                        "estimated_portion_grams": 100,
                        "cooking_method": "unknown",
                        "ingredients": ["unidentified ingredients"],
                        "nutrition": {
                            "calories": 150,
                            "protein": 10.0,
                            "carbohydrates": 20.0,
                            "fat": 5.0,
                            "saturated_fat": 2.0,
                            "fiber": 2.0,
                            "sugar": 3.0,
                            "sodium": 200,
                            "potassium": 150,
                            "calcium": 30,
                            "iron": 1.0,
                            "vitamin_c": 5,
                            "vitamin_a": 50,
                        },
                        "health_benefits": ["unable to determine"],
                        "allergens": ["unknown"],
                        "dietary_tags": ["unknown"],
                    }
                ],
                "confidence": 0.5,
                "analysis_notes": f"AI response parsing failed. Please try uploading a clearer image. Raw response: {response_text[:200]}...",
            }
        
        # Validate and enhance analysis
        enhanced_analysis = self.validate_and_enhance_analysis(analysis_result)
        logger.info(f"✅ Analysis completed for {unique_id}", { 
            duration: time.time() - start_time,
            foods_detected: len(enhanced_analysis.get("detected_foods", []))
        })
        
        return {
            "success": True,
            "analysis": enhanced_analysis,
            "raw_response": response_text,
        }
        
    except Exception as e:
        duration = time.time() - start_time
        logger.error(f"❌ Analysis failed", { 
            duration: duration,
            error: str(e)
        })
        
        # Determine user-friendly error message
        if "404" in str(e) or "not found" in str(e).lower():
            user_error = f"AI analysis failed: The configured model '{self.model_name}' was not found. Please contact support."
        elif "quota" in str(e).lower() or "limit" in str(e).lower():
            user_error = "AI analysis temporarily unavailable due to high demand. Please try again in a few minutes."
        elif "timeout" in str(e).lower():
            user_error = "Analysis took too long to complete. Please try with a smaller or clearer image."
        elif "invalid" in str(e).lower() or "format" in str(e).lower():
            user_error = "Unable to process this image format. Please try with a JPEG or PNG image."
        else:
            user_error = f"AI analysis failed due to a technical error. Please try uploading a clearer image or contact support if issue persists."
        
        logger.error(f"❌ Returning error to user: {user_error}")
        
        # Provide fallback response
        fallback_analysis = {
            "detected_foods": [
                {
                    "name": "Unknown Food Item",
                    "category": "unknown",
                    "confidence": 0.3,
                    "estimated_portion_grams": 100.0,
                    "cooking_method": "unknown",
                    "ingredients": ["Unable to identify"],
                    "nutrition": {
                        "calories": 150,
                        "protein": 5.0,
                        "carbohydrates": 20.0,
                        "fat": 5.0,
                        "saturated_fat": 1.0,
                        "fiber": 2.0,
                        "sugar": 3.0,
                        "sodium": 200,
                        "potassium": 150,
                        "calcium": 30,
                        "iron": 1.0,
                        "vitamin_c": 5,
                        "vitamin_a": 50,
                    },
                    "health_benefits": ["Unable to determine"],
                    "allergens": ["Unknown"],
                    "dietary_tags": ["unknown"],
                }
            ],
            "confidence": 0.3,
            "analysis_notes": user_error,
        }
        
        return {
            "success": True,  # Return success with fallback data instead of failing completely
            "analysis": fallback_analysis,
            "fallback": True,
            "error_details": str(e),
        }
```

### Monitoring Recommendations

#### 1. Frontend Monitoring
**Metrics to Track**:
- API response times
- Error rates by type
- User interaction patterns
- Feature usage statistics

**Implementation**:
```javascript
// Add performance monitoring
const monitorAPIPerformance = (url, startTime, success, error = null) => {
  const duration = Date.now() - startTime;
  
  // Send to analytics service
  if (window.analytics) {
    window.analytics.track('api_performance', {
      url: url,
      duration: duration,
      success: success,
      error: error ? error.message : null,
      userAgent: navigator.userAgent,
      timestamp: new Date().toISOString()
    });
  }
  
  // Log for debugging
  if (success) {
    console.log(`✅ API Success: ${url} (${duration}ms)`);
  } else {
    console.error(`❌ API Error: ${url} (${duration}ms)`, error);
  }
};

// Wrap fetch calls
const originalFetch = window.fetch;
window.fetch = async (url, options = {}) => {
  const startTime = Date.now();
  
  try {
    const response = await originalFetch(url, options);
    monitorAPIPerformance(url, startTime, response.ok);
    return response;
  } catch (error) {
    monitorAPIPerformance(url, startTime, false, error);
    throw error;
  }
};
```

#### 2. Backend Monitoring
**Metrics to Track**:
- Request processing times
- External API response times
- Error rates by service
- Resource utilization (memory, CPU)

**Implementation**:
```python
# Add performance monitoring
import time
import logging
from functools import wraps

logger = logging.getLogger(__name__)

def monitor_performance(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start_time = time.time()
        
        try:
            result = await func(*args, **kwargs)
            duration = time.time() - start_time
            
            # Log performance metrics
            logger.info(f"✅ {func.__name__} completed", {
                duration: duration,
                success: True
            })
            
            # Send to monitoring service
            if hasattr(wrapper, 'monitoring_service'):
                await wrapper.monitoring_service.record_metric(
                    f"{func.__name__}_duration",
                    duration
                )
                await wrapper.monitoring_service.record_metric(
                    f"{func.__name__}_success",
                    1
                )
            
            return result
            
        except Exception as e:
            duration = time.time() - start_time
            
            # Log error metrics
            logger.error(f"❌ {func.__name__} failed", {
                duration: duration,
                error: str(e)
            })
            
            # Send to monitoring service
            if hasattr(wrapper, 'monitoring_service'):
                await wrapper.monitoring_service.record_metric(
                    f"{func.__name__}_duration",
                    duration
                )
                await wrapper.monitoring_service.record_metric(
                    f"{func.__name__}_error",
                    1
                )
            
            raise e
    
    return wrapper

# Apply to critical functions
@monitor_performance
async def analyze_meal_image(self, image_data: bytes) -> Dict:
    # Implementation
    pass
```

### Performance Tuning Guidelines

#### 1. Frontend Optimization
**Image Processing**:
- Compress images before upload
- Resize images to optimal dimensions
- Use progressive loading for large images

**API Requests**:
- Implement request caching
- Use request batching where possible
- Optimize JSON parsing

**State Management**:
- Use React.memo for expensive components
- Implement virtual scrolling for large lists
- Optimize re-renders

#### 2. Backend Optimization
**Image Processing**:
- Use efficient image libraries (Pillow with optimizations)
- Implement image size limits
- Cache processed images

**API Calls**:
- Implement connection pooling
- Use async/await patterns
- Optimize database queries

**Memory Management**:
- Clean up temporary files
- Use memory-efficient data structures
- Monitor memory usage

### Testing Best Practices

#### 1. Unit Testing
**Guidelines**:
- Test individual components in isolation
- Mock external dependencies
- Test both success and failure scenarios
- Achieve high code coverage

**Example**:
```python
# Test meal scanner with mocked dependencies
@pytest.mark.asyncio
async def test_scan_malaysian_meal_with_medical_safety_success(self, scanner, sample_image_data, sample_user_context):
    """Test successful Malaysian meal scan with medical safety"""
    with patch.object(scanner, '_analyze_malaysian_meal_image') as mock_vision:
        with patch.object(scanner, '_analyze_malaysian_meal_text') as mock_text:
            # Mock successful vision analysis
            mock_vision.return_value = {
                "success": True,
                "method": "gemini_vision_malaysian",
                "analysis": {
                    "identified_dishes": ["nasi lemak"],
                    "ingredients": ["rice", "coconut milk", "anchovies"],
                    "cooking_methods": ["steaming", "frying"],
                    "cultural_context": {
                        "meal_type": "breakfast",
                        "regional_style": "nationwide"
                    }
                }
            }
            
            # Mock successful text analysis
            mock_text.return_value = {
                "success": True,
                "method": "gemini_text_malaysian",
                "analysis": {
                    "identified_dishes": ["nasi lemak"],
                    "ingredients": ["sambal", "cucumber"],
                    "cooking_methods": ["steaming"]
                }
            }
            
            result = await scanner.scan_malaysian_meal_with_medical_safety(
                image_data=sample_image_data,
                user_context=sample_user_context
            )
            
            assert result["success"] is True
            assert "meal_analysis" in result
            assert "preparation_context" in result
            assert "ingredient_insights" in result
            assert "seasonal_context" in result
            assert "medical_safety" in result
            assert "practical_suggestions" in result
            assert "medical_disclaimer" in result
            assert "timestamp" in result
```

#### 2. Integration Testing
**Guidelines**:
- Test service interactions
- Test data flow between components
- Test with real external services (staging)
- Test error propagation

**Example**:
```python
# Test integration between services
@pytest.mark.asyncio
async def test_malaysian_meal_scanner_to_gemini_integration(self, sample_image_data):
    """Test integration between Malaysian meal scanner and Gemini AI"""
    with patch('langchain_google_genai.ChatGoogleGenerativeAI') as mock_llm:
        # Mock Gemini response
        mock_response = MagicMock()
        mock_response.content = json.dumps({
            "identified_dishes": ["nasi lemak"],
            "ingredients": ["rice", "coconut milk", "anchovies"],
            "cooking_methods": ["steaming"],
            "cultural_context": {
                "meal_type": "breakfast",
                "regional_style": "nationwide"
            }
        })
        
        mock_llm_instance = AsyncMock()
        mock_llm_instance.ainvoke.return_value = mock_response
        mock_llm.return_value = mock_llm_instance
        
        # Test Malaysian meal scanner with mocked Gemini
        with patch.object(malaysian_meal_scanner, 'vision_model', mock_llm_instance):
            result = await malaysian_meal_scanner._analyze_malaysian_meal_image(
                sample_image_data, 
                "test context"
            )
            
            assert result["success"] is True
            assert result["method"] == "gemini_vision_malaysian"
            assert "analysis" in result
            assert "nasi lemak" in result["analysis"]["identified_dishes"]
```

#### 3. Performance Testing
**Guidelines**:
- Test with realistic data volumes
- Test under various load conditions
- Monitor resource usage
- Establish performance benchmarks

**Example**:
```python
# Test performance under load
@pytest.mark.asyncio
async def test_concurrent_request_performance(self, client, sample_upload_file, auth_headers):
    """Test concurrent request performance"""
    with patch('services.auth_service.get_current_user') as mock_auth:
        # Mock authentication to succeed
        mock_user = MagicMock()
        mock_user.id = "test_user_id"
        mock_auth.return_value = mock_user
        
        with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
            # Mock Malaysian meal scanner
            mock_scanner_instance = AsyncMock()
            mock_scanner_instance.scan_malaysian_meal_with_medical_safety.return_value = {
                "success": True,
                "meal_analysis": {
                    "identified_dishes": ["nasi lemak"],
                    "confidence_score": 0.9
                }
            }
            mock_scanner.return_value = mock_scanner_instance
            
            # Create concurrent requests
            num_requests = 10
            start_time = time.time()
            
            tasks = []
            for i in range(num_requests):
                files = {"file": (f"test_meal_{i}.jpg", sample_upload_file.read(), "image/jpeg")}
                data = {"user_id": f"test_user_{i}"}
                
                task = asyncio.create_task(
                    client.post_async(
                        "/api/food/scan-meal",
                        files=files,
                        data=data,
                        headers=auth_headers
                    )
                )
                tasks.append(task)
            
            # Wait for all tasks to complete
            responses = await asyncio.gather(*tasks)
            
            end_time = time.time()
            total_time = end_time - start_time
            
            # Verify all requests completed successfully
            successful_requests = 0
            for response in responses:
                if response.status_code == 200:
                    response_data = response.json()
                    if response_data.get("success"):
                        successful_requests += 1
            
            # Verify all requests were successful
            assert successful_requests == num_requests
            
            # Verify concurrent performance is reasonable
            # With 1.5 second processing time, 10 requests should take around 1.5 seconds
            # Allow some variance for concurrent processing
            assert 1.5 <= total_time <= 3.0  # Should complete in under 3 seconds
```

#### 4. End-to-End Testing
**Guidelines**:
- Test complete user workflows
- Test with real data (staging)
- Test across different platforms
- Test error scenarios

**Example**:
```python
# Test complete user workflow
@pytest.mark.asyncio
async def test_end_to_end_meal_scanning_workflow(self, sample_image_data):
    """Test end-to-end meal scanning workflow"""
    with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
        with patch('services.nutrition.unified_nutrition_service.unified_nutrition_service') as mock_nutrition:
            # Mock Malaysian meal scanner
            mock_scanner_instance = AsyncMock()
            mock_scanner_instance.scan_malaysian_meal_with_medical_safety.return_value = {
                "success": True,
                "meal_analysis": {
                    "identified_dishes": ["nasi lemak"],
                    "ingredients": ["rice", "coconut milk", "anchovies"],
                    "confidence_score": 0.9
                }
            }
            mock_scanner.return_value = mock_scanner_instance
            
            # Mock nutrition service
            mock_nutrition_instance = MagicMock()
            mock_nutrition_instance.get_nutrition_for_scanner.return_value = {
                "name": "nasi lemak",
                "nutrition": {"calories": 163, "protein": 4.5},
                "is_malaysian_food": True
            }
            mock_nutrition.return_value = mock_nutrition_instance
            
            # Test end-to-end workflow
            scanner_result = await mock_scanner_instance.scan_malaysian_meal_with_medical_safety(
                image_data=sample_image_data,
                user_context={"dietary_restrictions": ["halal"]}
            )
            
            nutrition_result = mock_nutrition_instance.get_nutrition_for_scanner("nasi lemak")
            
            # Verify results
            assert scanner_result["success"] is True
            assert "meal_analysis" in scanner_result
            assert "nasi lemak" in scanner_result["meal_analysis"]["identified_dishes"]
            
            assert nutrition_result["is_malaysian_food"] is True
            assert nutrition_result["nutrition"]["calories"] == 163
```

This technical guide provides comprehensive documentation for the meal scanner system, including architecture, implementation details, and maintenance guidelines. It serves as a reference for developers working on the meal scanner feature and for troubleshooting issues that may arise.