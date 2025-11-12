# Malaysian Nutrition and Mood Scanner API Documentation

## Overview

This comprehensive API system provides advanced meal and mood scanning capabilities specifically optimized for Malaysian cuisine. It integrates multiple AI services, nutrition databases, and cultural context to deliver accurate and culturally relevant food analysis.

## Architecture

### Core Components

1. **Dual API Service** (`backend/services/nutrition/dual_api_service.py`)
   - Integrates Edamam and Spoonacular APIs
   - Implements intelligent fallback mechanisms
   - Features rate limiting and caching
   - Optimized for Malaysian food recognition

2. **LangChain Tools** (`backend/services/ai_ml/langchain_tools/nutrition_tools.py`)
   - Structured tool classes for nutrition analysis
   - Recipe search with Malaysian cuisine filters
   - Ingredient analysis with combination capabilities
   - Malaysian food lookup with cultural context

3. **Gemini Integration** (`backend/services/ai_ml/gemini_malaysian_integration.py`)
   - Advanced prompt engineering for Malaysian cuisine
   - Image analysis with cultural context
   - Emotion-food mapping for mood-based recommendations
   - Parameter extraction for local ingredient names

4. **FastAPI Endpoints** (`backend/routers/malaysian_nutrition.py`)
   - RESTful API with comprehensive error handling
   - Authentication and authorization
   - Input validation and sanitization
   - Malaysian cuisine specialization

5. **Monitoring Dashboard** (`backend/routers/api_monitoring.py`)
   - Real-time API usage metrics
   - System performance monitoring
   - Malaysian dish analysis statistics
   - Health status tracking

## API Endpoints

### Nutrition Analysis

#### POST `/api/malaysian-nutrition/analyze-nutrition`
Analyzes nutritional content with Malaysian context.

**Request Body:**
```json
{
  "food_query": "nasi lemak",
  "prefer_api": "edamam",  // Optional: "edamam" or "spoonacular"
  "portion_size": 150.0,        // Optional: Portion size in grams
  "include_malaysian_context": true  // Optional: Include cultural context
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "food_name": "nasi lemak",
    "ingredients": ["rice", "coconut milk", "anchovies", "peanuts", "egg", "sambal"],
    "nutrition_per_100g": {
      "calories": 163,
      "protein": 4.5,
      "carbs": 23,
      "fat": 6.5,
      "fiber": 1.2,
      "sugar": 2.1,
      "sodium": 320
    },
    "nutrition_for_portion": {  // If portion_size != 100
      "calories": 244.5,
      "protein": 6.75,
      "carbs": 34.5,
      "fat": 9.75,
      "fiber": 1.8,
      "sugar": 3.15,
      "sodium": 480
    },
    "portion_size": 150.0,
    "food_category": "traditional_dish",
    "cultural_context": "national_dish",
    "confidence": 0.95
  },
  "malaysian_context": {  // If include_malaysian_context = true
    "local_ingredients": [
      {
        "english": "coconut milk",
        "malay": "santan",
        "context": "rice cooked in coconut milk"
      }
    ],
    "cultural_significance": "national_dish",
    "traditional_preparation": "steamed rice with various accompaniments",
    "health_considerations": ["High in saturated fats", "Balance with vegetables"],
    "regional_variations": ["nasi lemak utara", "nasi lemak selatan"]
  },
  "source": "malaysian_cache",  // "edamam", "spoonacular", or "malaysian_cache"
  "timestamp": "2023-11-09T18:22:30.599Z"
}
```

### Meal Image Analysis

#### POST `/api/malaysian-nutrition/analyze-meal-image`
Analyzes meal image with Malaysian cultural context using Gemini Vision.

**Request:**
- `file`: Image file (multipart/form-data)
- `include_malaysian_context`: boolean (form field)
- `text_query`: string (form field, optional)

**Response:**
```json
{
  "success": true,
  "analysis": {
    "identified_foods": ["nasi lemak"],
    "ingredients": ["rice", "coconut milk", "anchovies", "sambal"],
    "cooking_methods": ["steaming", "frying"],
    "cultural_context": {
      "meal_type": "breakfast",
      "regional_origin": "nationwide",
      "festive_context": {
        "hari_raya": ["suitable for festive occasions"]
      }
    },
    "health_insights": {
      "traditional_wisdom": ["Coconut milk provides energy", "Sambal contains antioxidants"],
      "modern_nutrition": ["Balance protein and carbs", "Monitor sodium intake"],
      "cultural_considerations": ["Traditional breakfast food", "Often eaten with family"]
    },
    "recommendations": ["Add ulam for fiber", "Use less coconut oil for health"]
  },
  "nutrition": {
    "total_nutrition": {
      "calories": 450,
      "protein": 12.5,
      "carbs": 65,
      "fat": 18.5
    }
  },
  "malaysian_context": {
    "halal_status": "likely_halal",
    "regional_popularity": ["penang", "kuala_lumpur", "johor"],
    "traditional_pairings": ["kuih-muih", "teh_tarik"]
  },
  "timestamp": "2023-11-09T18:22:30.599Z"
}
```

### Recipe Search

#### POST `/api/malaysian-nutrition/search-recipes`
Searches recipes with Malaysian cuisine filters.

**Request Body:**
```json
{
  "query": "chicken curry",
  "cuisine": "malaysian",  // Optional: "malaysian", "chinese", "indian", etc.
  "dietary_restrictions": ["halal"],  // Optional: ["halal", "vegetarian", "vegan"]
  "max_results": 5,          // Optional: Maximum number of results
  "include_nutrition": true   // Optional: Include nutritional information
}
```

**Response:**
```json
{
  "success": true,
  "query": "chicken curry",
  "cuisine": "malaysian",
  "dietary_restrictions": ["halal"],
  "recipes": [
    {
      "id": "recipe_123",
      "title": "Malaysian Chicken Curry",
      "image": "https://example.com/recipe.jpg",
      "ready_in_minutes": 45,
      "servings": 4,
      "source": "spoonacular",
      "ingredients": ["chicken", "coconut milk", "onions", "garlic", "ginger", "chili powder"],
      "instructions": [
        "Heat oil in a wok",
        "Add garlic and ginger, stir-fry",
        "Add chicken pieces, cook until golden",
        "Add coconut milk and spices",
        "Simmer until chicken is cooked through"
      ],
      "nutrition": {
        "calories_per_serving": 320,
        "protein": 25,
        "carbs": 12,
        "fat": 20
      },
      "cuisines": ["malaysian", "asian"],
      "dish_types": ["main_course"],
      "malaysian_context": {
        "halal_status": "likely_halal",
        "regional_popularity": ["nationwide"],
        "festive_suitability": ["hari_raya", "family_gatherings"],
        "traditional_pairings": ["nasi putih", "acar"],
        "malaysian_variations": ["kari ayam kampung", "gulai ayam"]
      }
    }
  ],
  "total_results": 5,
  "source": "spoonacular",
  "timestamp": "2023-11-09T18:22:30.599Z"
}
```

### Mood-Food Connection Analysis

#### POST `/api/malaysian-nutrition/analyze-mood-food-connection`
Analyzes connection between mood and food preferences with Malaysian cultural context.

**Request Body:**
```json
{
  "current_mood": "happy",  // "happy", "sad", "stressed", "energetic", "angry", "anxious", "neutral"
  "food_preferences": ["nasi lemak", "cendol"],  // Optional: Preferred food items
  "dietary_restrictions": ["halal"],          // Optional: Dietary restrictions
  "spice_tolerance": "medium"               // Optional: "mild", "medium", "spicy"
}
```

**Response:**
```json
{
  "success": true,
  "current_mood": "happy",
  "mood_analysis": {
    "emotional_state": "positive",
    "nutritional_needs": ["balanced_meals", "moderate_calories", "social_foods"],
    "cultural_considerations": ["festive_foods_appropriate", "family_style_dining"],
    "avoid": ["excessively_spicy", "heavy_fats"]
  },
  "malaysian_recommendations": [
    {
      "name": "nasi lemak",
      "mood_suitability": "happy",
      "nutrition": {
        "calories": 163,
        "protein": 4.5,
        "carbs": 23,
        "fat": 6.5
      },
      "cultural_context": {
        "meal_timing": "breakfast",
        "cultural_significance": "national_dish",
        "regional_popularity": "nationwide"
      },
      "preparation_suggestions": ["Share with family", "Festive presentation", "Add colorful garnishes"]
    },
    {
      "name": "cendol",
      "mood_suitability": "happy",
      "nutrition": {
        "calories": 180,
        "protein": 2.0,
        "carbs": 35,
        "fat": 3.0
      },
      "cultural_context": {
        "meal_timing": "dessert_snack",
        "cultural_significance": "street_food_culture",
        "regional_popularity": "nationwide"
      },
      "preparation_suggestions": ["Serve chilled", "Garnish with palm sugar", "Enjoy as afternoon treat"]
    }
  ],
  "emotion_food_mapping": {
    "happy": {
      "food_preferences": ["sweet_foods", "festive_dishes", "colorful_meals"],
      "malaysian_dishes": ["kuih_muih", "cendol", "ais_kacang", "teh_tarik"],
      "nutritional_focus": ["moderate_calories", "comfort_foods", "social_foods"],
      "avoid": ["heavy_spicy", "bitter_tastes"]
    }
  },
  "timestamp": "2023-11-09T18:22:30.599Z"
}
```

### Meal Planning

#### POST `/api/malaysian-nutrition/create-meal-plan`
Creates personalized Malaysian meal plan.

**Request Body:**
```json
{
  "query": "create 7 day meal plan",
  "duration_days": 7,           // Optional: Duration in days
  "meals_per_day": 3,          // Optional: Number of meals per day
  "calories_per_day": 2000,      // Optional: Target calories per day
  "cuisine_preference": "malaysian", // Optional: Preferred cuisine
  "dietary_restrictions": ["halal"]   // Optional: Dietary restrictions
}
```

**Response:**
```json
{
  "success": true,
  "query": "create 7 day meal plan",
  "requirements": {
    "duration": 7,
    "meals_per_day": 3,
    "calories_per_day": 2000,
    "dietary_restrictions": ["halal"],
    "cuisine_preference": "malaysian",
    "spice_level": "medium"
  },
  "meal_plan": {
    "duration_days": 7,
    "daily_calories": 2000,
    "meals": [
      {
        "day": 1,
        "date": "2023-11-09",
        "daily_meals": [
          {
            "meal_type": "breakfast",
            "dish": "nasi lemak",
            "nutrition": {
              "calories": 488,
              "protein": 13.5,
              "carbs": 69,
              "fat": 19.5
            },
            "malaysian_context": {
              "meal_timing_appropriateness": "appropriate",
              "cultural_etiquette": ["Eat with right hand", "Share food if offered"],
              "traditional_accompaniments": ["sambal", "ikan bilis"],
              "serving_suggestions": ["Serve on banana leaf", "Enjoy with family"]
            }
          },
          {
            "meal_type": "lunch",
            "dish": "char kway teow",
            "nutrition": {
              "calories": 555,
              "protein": 24.6,
              "carbs": 84,
              "fat": 17.4
            },
            "malaysian_context": {
              "meal_timing_appropriateness": "appropriate",
              "cultural_etiquette": ["Use chopsticks", "Share if offered"],
              "traditional_accompaniments": ["pickled_chilies", "chinese_tea"],
              "serving_suggestions": ["Serve hot", "Eat immediately after cooking"]
            }
          },
          {
            "meal_type": "dinner",
            "dish": "rendang with rice",
            "nutrition": {
              "calories": 594,
              "protein": 49.5,
              "carbs": 18.6,
              "fat": 25.6
            },
            "malaysian_context": {
              "meal_timing_appropriateness": "appropriate",
              "cultural_etiquette": ["Serve with rice", "Share if offered"],
              "traditional_accompaniments": ["cucumber", "kerabu"],
              "serving_suggestions": ["Serve with love", "Enjoy with family"]
            }
          }
        ]
      }
      // ... more days
    ]
  },
  "timestamp": "2023-11-09T18:22:30.599Z"
}
```

### Malaysian Food Lookup

#### GET `/api/malaysian-nutrition/malaysian-food-lookup/{food_name}`
Lookup Malaysian food information from local database.

**Parameters:**
- `food_name`: Malaysian food name (path parameter)
- `include_variations`: boolean (query parameter, default: true)

**Response:**
```json
{
  "success": true,
  "food_info": {
    "name": "nasi lemak",
    "local_name": "nasi lemak",
    "description": "Coconut rice with anchovies, peanuts, and egg, served with sambal",
    "cultural_significance": "National dish of Malaysia, considered breakfast food but eaten any time",
    "region": "Nationwide with regional variations",
    "traditional_pairing": ["ikan bilis", "cucumber", "sambal", "kuih-muih"],
    "key_ingredients": ["rice", "coconut milk", "anchovies", "peanuts", "chili", "tamarind"],
    "health_benefits": ["Energy from coconut milk", "Protein from anchovies", "Fiber from rice"],
    "street_food": true,
    "festive_food": false,
    "spice_level": "medium",
    "cooking_method": "steaming",
    "nutrition_per_100g": {
      "calories": 163,
      "protein": 4.5,
      "carbs": 23,
      "fat": 6.5,
      "fiber": 1.2,
      "sugar": 2.1,
      "sodium": 320
    },
    "typical_serving_size": 350,
    "preparation_time": 45,
    "dietary_considerations": ["Contains peanuts (allergen)", "High in saturated fats"],
    "regional_variations": [
      "Nasi Lemak Utara (Northern style)",
      "Nasi Lemak Selatan (Southern style)",
      "Nasi Lemak Johor (Johor style)"
    ],
    "similar_dishes": ["nasi dagang", "nasi kerabu", "nasi tomato"]
  },
  "food_name": "nasi lemak",
  "timestamp": "2023-11-09T18:22:30.599Z"
}
```

### API Status

#### GET `/api/malaysian-nutrition/api-status`
Get current API status and rate limit information.

**Response:**
```json
{
  "success": true,
  "data": {
    "edamam": {
      "available": true,
      "rate_limit_remaining": 9750,
      "time_until_reset": 3600,
      "status": "available"
    },
    "spoonacular": {
      "available": true,
      "rate_limit_remaining": 125,
      "time_until_reset": 1800,
      "status": "available"
    },
    "cache": {
      "malaysian_dishes_cached": 5,
      "general_cache_size": 25,
      "cache_ttl": 3600
    }
  },
  "message": "API status retrieved successfully",
  "timestamp": "2023-11-09T18:22:30.599Z"
}
```

### User Preferences

#### GET `/api/malaysian-nutrition/user-preferences`
Get user's Malaysian cuisine preferences.

**Response:**
```json
{
  "success": true,
  "data": {
    "dietary_restrictions": ["halal"],
    "spice_tolerance": "medium",
    "cuisine_preference": "malaysian",
    "regional_preferences": ["penang", "kuala_lumpur"],
    "cultural_considerations": ["right_hand_eating", "halal_certification"],
    "favorite_dishes": ["nasi lemak", "char kway teow", "laksa"],
    "allergies": ["peanuts", "shellfish"]
  },
  "message": "User preferences retrieved successfully",
  "timestamp": "2023-11-09T18:22:30.599Z"
}
```

#### POST `/api/malaysian-nutrition/user-preferences`
Update user's Malaysian cuisine preferences.

**Request Body:**
```json
{
  "dietary_restrictions": ["halal", "no_peanuts"],
  "spice_tolerance": "mild",
  "cuisine_preference": "malaysian",
  "regional_preferences": ["penang"],
  "favorite_dishes": ["nasi lemak", "satay"],
  "allergies": ["peanuts", "shellfish"]
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "dietary_restrictions": ["halal", "no_peanuts"],
    "spice_tolerance": "mild",
    "cuisine_preference": "malaysian",
    "regional_preferences": ["penang"],
    "favorite_dishes": ["nasi lemak", "satay"],
    "allergies": ["peanuts", "shellfish"]
  },
  "message": "User preferences updated successfully",
  "timestamp": "2023-11-09T18:22:30.599Z"
}
```

## Monitoring Dashboard

### GET `/api/malaysian-nutrition/dashboard`
Get comprehensive monitoring dashboard (admin access required).

**Response:**
```json
{
  "success": true,
  "data": {
    "api_metrics": {
      "endpoint": "/analyze-nutrition",
      "method": "POST",
      "requests_count": 1250,
      "success_count": 1180,
      "error_count": 70,
      "avg_response_time": 245.5,
      "last_request_time": "2023-11-09T18:20:15.123Z",
      "success_rate": 94.4
    },
    "malaysian_dish_metrics": {
      "dish_name": "nasi lemak",
      "analysis_count": 320,
      "cache_hit_rate": 85.5,
      "avg_analysis_time": 180.2,
      "regional_popularity": {
        "kuala_lumpur": 145,
        "penang": 95,
        "johor": 80
      }
    },
    "system_performance": {
      "cpu_usage": 45.2,
      "memory_usage": 62.8,
      "disk_usage": 35.6,
      "active_connections": 25,
      "uptime_seconds": 86400,
      "uptime_formatted": "1 day, 0:00:00"
    },
    "api_health_status": [
      {
        "api_name": "edamam",
        "status": "healthy",
        "last_check": "2023-11-09T18:22:30.599Z",
        "response_time": 120.5,
        "error_message": null
      },
      {
        "api_name": "spoonacular",
        "status": "degraded",
        "last_check": "2023-11-09T18:22:30.599Z",
        "response_time": 350.0,
        "error_message": "Rate limit approaching"
      },
      {
        "api_name": "gemini",
        "status": "healthy",
        "last_check": "2023-11-09T18:22:30.599Z",
        "response_time": 180.0,
        "error_message": null
      }
    ]
  },
  "timestamp": "2023-11-09T18:22:30.599Z"
}
```

## Malaysian Cuisine Specialization

### Local Ingredient Name Mapping

The system includes comprehensive mapping between English and Malaysian ingredient names:

| English Name | Malaysian Name | Context |
|-------------|----------------|---------|
| Coconut milk | Santan | Base for many Malaysian dishes |
| Shrimp paste | Belacan | Fermented shrimp paste for flavor |
| Fermented soybean | Tempeh | Protein-rich vegetarian option |
| Water spinach | Kangkung | Common leafy green |
| Bitter bean | Petai | Strong-smelling bean |
| Chinese cabbage | Sawi | Common vegetable |
| Chinese broccoli | Kailan | Common vegetable |
| Traditional salad herbs | Ulam | Raw herbs with sambal |
| Malay salad | Kerabu | Mixed vegetable salad |
| Malay curry | Gulai | Coconut milk-based curry |
| Indian-inspired curry | Kari | Indian-influenced curry |
| Dry spicy meat curry | Rendang | Slow-cooked dry curry |
| Coconut milk rich | Lemak | Indicates coconut milk base |
| Spicy/hot | Pedas | Indicates spiciness |
| Red chili cooked | Masak merah | Cooked with chili |
| Black sweet soy cooked | Masak hitam | Cooked with sweet soy |

### Regional Specialties

The system recognizes and provides context for regional Malaysian specialties:

| Region | Signature Dishes | Cultural Notes |
|---------|----------------|--------------|
| Penang | Char Kway Teow, Assam Laksa, Hokkien Mee | Nyonya cuisine, street food culture |
| Kelantan | Nasi Kerabu, Ayam Percik, Nasi Dagang | East coast flavors, traditional cooking |
| Sabah | Hinava, Ambuyat, Nasi Kuning | Borneo indigenous ingredients |
| Sarawak | Manok Pansoh, Kolo Mee, Sarawak Laksa | Borneo indigenous cooking methods |
| Johor | Laksa Johor, Mee Bandung, Nasi Briyani | Southern Malaysian with Singapore influence |
| Melaka | Asam Pedas, Cendol, Satay Celup | Historical trading port influences |

### Festive Foods

The system recognizes Malaysian festive foods and their cultural significance:

| Festival | Traditional Foods | Cultural Significance |
|----------|-------------------|-------------------|
| Hari Raya | Rendang, Ketupat, Satay, Lemang, Kuih Raya | Eid celebration, family gatherings |
| Chinese New Year | Yee Sang, Nian Gao, Bak Kwa | Lunar new year, prosperity symbols |
| Deepavali | Murukku, Ladoo, Payasam | Festival of lights, Indian traditions |
| Christmas | Fruit Cake, Roast Chicken, Log Cake | Western influence, modern adaptations |

## Error Handling

The API implements comprehensive error handling with the following error codes:

| Status Code | Description | Example Scenarios |
|-------------|-------------|------------------|
| 400 | Bad Request | Invalid food query, missing required parameters |
| 401 | Unauthorized | Missing or invalid authentication token |
| 403 | Forbidden | Admin access required for monitoring endpoints |
| 404 | Not Found | Malaysian food not found in database |
| 429 | Too Many Requests | API rate limit exceeded |
| 500 | Internal Server Error | Unexpected server error, external API failure |

## Rate Limiting

The system implements intelligent rate limiting to ensure fair usage:

- **Edamam API**: 10,000 requests per day (free tier)
- **Spoonacular API**: 150 requests per day (free tier)
- **Gemini API**: Based on available quota
- **Cache Hit Optimization**: Common Malaysian dishes cached to reduce API calls

## Caching Strategy

The system uses multi-level caching for optimal performance:

1. **Malaysian Dishes Cache**: Pre-loaded common dishes (Nasi Lemak, Char Kway Teow, etc.)
2. **API Response Cache**: Temporary cache for API responses (1-hour TTL)
3. **User Preferences Cache**: Store user preferences for quick access
4. **Regional Variations Cache**: Cache regional dish variations

## Testing

The system includes comprehensive unit tests covering:

- Malaysian dish analysis accuracy
- API integration and fallback mechanisms
- Rate limiting functionality
- Cache performance
- Error handling scenarios
- Malaysian ingredient name mapping
- Regional specialty recognition
- Festive food associations

## Integration Examples

### JavaScript/Frontend Integration

```javascript
// Analyze nutrition for Malaysian dish
async function analyzeNutrition(foodName) {
  const response = await fetch('/api/malaysian-nutrition/analyze-nutrition', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${authToken}`
    },
    body: JSON.stringify({
      food_query: foodName,
      include_malaysian_context: true
    })
  });
  
  const result = await response.json();
  return result.data;
}

// Analyze meal image with Malaysian context
async function analyzeMealImage(imageFile) {
  const formData = new FormData();
  formData.append('file', imageFile);
  formData.append('include_malaysian_context', 'true');
  
  const response = await fetch('/api/malaysian-nutrition/analyze-meal-image', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${authToken}`
    },
    body: formData
  });
  
  const result = await response.json();
  return result.analysis;
}

// Get mood-based food recommendations
async function getMoodFoodRecommendations(currentMood) {
  const response = await fetch('/api/malaysian-nutrition/analyze-mood-food-connection', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${authToken}`
    },
    body: JSON.stringify({
      current_mood: currentMood,
      dietary_restrictions: ['halal']
    })
  });
  
  const result = await response.json();
  return result.malaysian_recommendations;
}
```

### Python/Backend Integration

```python
from services.nutrition.dual_api_service import dual_api_service
from services.ai_ml.gemini_malaysian_integration import gemini_malaysian_integration

# Analyze Malaysian dish
async def analyze_malaysian_dish(dish_name):
    result = await dual_api_service.analyze_nutrition(dish_name)
    if result.get("success"):
        # Add Malaysian context
        malaysian_context = await _add_malaysian_context(result["data"])
        result["malaysian_context"] = malaysian_context
    return result

# Analyze meal image with Malaysian context
async def analyze_malaysian_meal_image(image_data):
    result = await gemini_malaysian_integration.analyze_meal_with_malaysian_context(
        image_data=image_data
    )
    return result

# Get mood-based Malaysian food recommendations
async def get_malaysian_mood_recommendations(current_mood):
    result = await gemini_malaysian_integration.analyze_food_mood_connection(
        current_mood=current_mood
    )
    return result
```

## Deployment Considerations

### Environment Variables

Required environment variables for the system:

```bash
# API Keys
EDAMAM_APP_ID=your_edamam_app_id
EDAMAM_APP_KEY=your_edamam_app_key
SPOONACULAR_API_KEY=your_spoonacular_api_key
GEMINI_API_KEY=your_gemini_api_key

# Database
DATABASE_URL=postgresql://user:password@localhost/kkt_db

# Security
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# API Configuration
API_V1_STR=/api/v1
CORS_ORIGINS=["http://localhost:3000", "https://yourdomain.com"]
```

### Docker Deployment

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Kubernetes Deployment

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: malaysian-nutrition-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: malaysian-nutrition-api
  template:
    metadata:
      labels:
        app: malaysian-nutrition-api
    spec:
      containers:
      - name: api
        image: malaysian-nutrition-api:latest
        ports:
        - containerPort: 8000
        env:
        - name: EDAMAM_APP_ID
          valueFrom:
            secretKeyRef:
              name: api-secrets
              key: edamam-app-id
        - name: EDAMAM_APP_KEY
          valueFrom:
            secretKeyRef:
              name: api-secrets
              key: edamam-app-key
        - name: SPOONACULAR_API_KEY
          valueFrom:
            secretKeyRef:
              name: api-secrets
              key: spoonacular-api-key
        - name: GEMINI_API_KEY
          valueFrom:
            secretKeyRef:
              name: api-secrets
              key: gemini-api-key
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
```

## Performance Optimization

### Database Optimization

- Index frequently queried Malaysian dishes
- Implement connection pooling for database
- Use read replicas for monitoring dashboard
- Cache common nutrition calculations

### API Response Optimization

- Implement response compression
- Use HTTP/2 for multiplexing
- Set appropriate cache headers
- Minimize response payload size

### Caching Strategy

- Redis for distributed caching in production
- Local in-memory cache for development
- CDN for static assets (images, documentation)
- Pre-warm cache with common Malaysian dishes

## Security Considerations

### Authentication & Authorization

- JWT-based authentication with short expiration
- Role-based access control (admin vs. user)
- API key rotation for external services
- Rate limiting per user and per IP

### Input Validation

- Sanitize all user inputs
- Validate file uploads (type, size, format)
- Implement request size limits
- Use parameterized queries to prevent injection

### Data Privacy

- Encrypt sensitive user data
- Anonymize monitoring metrics
- Implement data retention policies
- Comply with Malaysian data protection regulations

## Future Enhancements

### Planned Features

1. **Voice Recognition**: Add voice input for Malaysian dish names
2. **AR Integration**: Augmented reality for portion size estimation
3. **Social Features**: Share Malaysian meals with community
4. **Recipe Generator**: AI-powered Malaysian recipe creation
5. **Halal Certification**: Integration with halal certification bodies

### Technology Roadmap

1. **Microservices Architecture**: Split into specialized services
2. **GraphQL API**: More efficient data fetching
3. **Real-time Notifications**: WebSocket for live updates
4. **Mobile SDK**: Native mobile applications
5. **IoT Integration**: Smart kitchen appliance connectivity

## Support

For technical support, API documentation updates, and feature requests:

- **Documentation**: https://docs.kkt-malaysian-nutrition.com
- **API Status**: https://status.kkt-malaysian-nutrition.com
- **Support Email**: support@kkt-malaysian-nutrition.com
- **GitHub Repository**: https://github.com/kkt/malaysian-nutrition-api

## Changelog

### Version 1.0.0 (2023-11-09)
- Initial release with core Malaysian nutrition analysis
- Dual API integration (Edamam + Spoonacular)
- Gemini AI integration with Malaysian context
- Comprehensive monitoring dashboard
- Full unit test coverage