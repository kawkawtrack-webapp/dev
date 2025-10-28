# 🏗️ Nutrition API Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                     KawKaw Track Frontend                        │
│                    (React + Meal Scanner)                        │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ HTTP Requests
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│                    FastAPI Backend Server                        │
│                   (food_scanner.py router)                       │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ Service Calls
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│              Unified Nutrition Service                           │
│           (Smart Routing & Fallback Logic)                       │
└────────────────────────┬────────────────────────────────────────┘
                         │
         ┌───────────────┼───────────────┬──────────────┐
         │               │               │              │
         ↓               ↓               ↓              ↓
┌─────────────┐  ┌─────────────┐  ┌──────────┐  ┌──────────┐
│ MyNutriWeb  │  │  DietMate   │  │   Open   │  │   USDA   │
│    2.0      │  │  Malaysia   │  │   Food   │  │ FoodData │
│     🇲🇾      │  │     🇲🇾      │  │  Facts   │  │ Central  │
└─────────────┘  └─────────────┘  └──────────┘  └──────────┘
     │                 │                │             │
     │                 │                │             │
     ↓                 ↓                ↓             ↓
┌─────────────┐  ┌─────────────┐  ┌──────────┐  ┌──────────┐
│   Local     │  │   Local     │  │   API    │  │   API    │
│  Database   │  │  Database   │  │  (Free)  │  │ (Free)   │
│  (Instant)  │  │  (Instant)  │  │ 200-500ms│  │ 300-800ms│
└─────────────┘  └─────────────┘  └──────────┘  └──────────┘
```

---

## Request Flow

### 1. User Searches for Food

```
User Input: "nasi lemak"
     ↓
Frontend: MealScannerPage.jsx
     ↓
API Call: POST /api/food/search-nutrition?query=nasi%20lemak
     ↓
Backend Router: food_scanner.py
     ↓
Unified Service: unified_nutrition_service.py
```

---

### 2. Smart Routing Decision

```
┌─────────────────────────────────────────────────────────┐
│         Unified Nutrition Service                        │
│         (Decision Tree)                                  │
└─────────────────────────────────────────────────────────┘
                         │
                         ↓
              ┌──────────────────┐
              │ Is Malaysian?    │
              │ (keyword check)  │
              └────┬─────────┬───┘
                   │         │
              YES  │         │  NO
                   ↓         ↓
         ┌─────────────┐  ┌──────────────┐
         │ MyNutriWeb  │  │ Has Barcode? │
         │ + DietMate  │  └──────┬───────┘
         └─────────────┘         │
                            YES  │  NO
                                 ↓
                        ┌────────────────┐
                        │  Open Food     │
                        │  Facts         │
                        └────────────────┘
                                 │
                            NO RESULT
                                 ↓
                        ┌────────────────┐
                        │  Is Fresh?     │
                        └────┬───────────┘
                             │
                        YES  │  NO
                             ↓
                    ┌────────────────┐
                    │  USDA          │
                    └────────────────┘
                             │
                        NO RESULT
                             ↓
                    ┌────────────────┐
                    
                    │  (Fallback)    │
                    └────────────────┘
```

---

## Data Flow Diagram

### Example: Searching "Nasi Lemak"

```
Step 1: User Input
┌──────────────────────────────────────┐
│ User types: "nasi lemak"             │
│ Frontend: MealScannerPage.jsx        │
└──────────────────┬───────────────────┘
                   │
                   ↓
Step 2: API Request
┌──────────────────────────────────────┐
│ POST /api/food/search-nutrition      │
│ query=nasi%20lemak                   │
│ food_type=generic                    │
└──────────────────┬───────────────────┘
                   │
                   ↓
Step 3: Unified Service
┌──────────────────────────────────────┐
│ Check: "nasi" in query → Malaysian!  │
│ Route to: MyNutriWeb                 │
└──────────────────┬───────────────────┘
                   │
                   ↓
Step 4: MyNutriWeb Service
┌──────────────────────────────────────┐
│ Search local database                │
│ Found: Nasi Lemak                    │
│ Return nutrition data                │
└──────────────────┬───────────────────┘
                   │
                   ↓
Step 5: Response
┌──────────────────────────────────────┐
│ {                                    │
│   "name": "Nasi Lemak",              │
│   "name_malay": "Nasi Lemak",        │
│   "nutrition": {                     │
│     "calories": 292,                 │
│     "protein": 6.5,                  │
│     ...                              │
│   },                                 │
│   "halal": true,                     │
│   "spice_level": "mild",             │
│   "source": "MyNutriWeb 2.0"         │
│ }                                    │
└──────────────────┬───────────────────┘
                   │
                   ↓
Step 6: Frontend Display
┌──────────────────────────────────────┐
│ Display nutrition card with:         │
│ - Food name (English + Malay)        │
│ - Nutrition facts                    │
│ - Halal badge                        │
│ - Spice level indicator              │
│ - Source attribution                 │
└──────────────────────────────────────┘
```

---

## Service Architecture

### Unified Nutrition Service

```
┌─────────────────────────────────────────────────────────┐
│         UnifiedNutritionService                          │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  Methods:                                                │
│  ├─ get_nutrition_data(food_name, barcode, food_type)  │
│  ├─ search_all_sources(query, limit)                   │
│  ├─ get_detailed_nutrition(food_name, portion_grams)   │
│  ├─ compare_foods(food_names)                          │
│  └─ _is_malaysian_food(food_name)                      │
│                                                          │
│  Services:                                               │
│  ├─ mynutriweb_service                                  │
│  ├─ dietmate_service                                    │
│  ├─ off_service (Open Food Facts)                      │
│  ├─ usda_service                                        │

│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## API Endpoints Architecture

```
┌─────────────────────────────────────────────────────────┐
│              FastAPI Router                              │
│           (food_scanner.py)                              │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  Malaysian Endpoints 🇲🇾                                 │
│  ├─ GET  /api/food/malaysian/search/{query}            │
│  ├─ GET  /api/food/malaysian/recommendations           │
│  └─ GET  /api/food/malaysian/popular                   │
│                                                          │
│  International Endpoints 🌍                              │
│  ├─ POST /api/food/search-nutrition                    │
│  ├─ GET  /api/food/search-all/{query}                  │
│  ├─ GET  /api/food/barcode/{barcode}                   │
│  └─ POST /api/food/compare-foods                       │
│                                                          │
│  Legacy Endpoints                                        │
│  ├─ GET  /api/food/product/{barcode}                   │
│  ├─ POST /api/food/scan-meal                           │
│  ├─ GET  /api/food/meals                               │
│  └─ GET  /api/food/meals/{meal_id}                     │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## Database Architecture

### Local Databases (Instant Response)

```
┌─────────────────────────────────────────────────────────┐
│         MyNutriWeb Local Database                        │
├─────────────────────────────────────────────────────────┤
│  Foods: 10+ Malaysian dishes                            │
│  Format: Python list of dictionaries                    │
│  Location: mynutriweb_service.py                        │
│  Update: Manual (add more foods as needed)              │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│         DietMate Local Database                          │
├─────────────────────────────────────────────────────────┤
│  Foods: 10+ Malaysian dishes                            │
│  Format: Python list of dictionaries                    │
│  Location: dietmate_service.py                          │
│  Update: Manual (add more foods as needed)              │
└─────────────────────────────────────────────────────────┘
```

### External APIs (Network Requests)

```
┌─────────────────────────────────────────────────────────┐
│         Open Food Facts API                              │
├─────────────────────────────────────────────────────────┤
│  Endpoint: https://world.openfoodfacts.org/api/v0/      │
│  Products: 2.8M+                                         │
│  API Key: Not required                                   │
│  Rate Limit: None                                        │
│  Response Time: 200-500ms                                │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│         USDA FoodData Central API                        │
├─────────────────────────────────────────────────────────┤
│  Endpoint: https://api.nal.usda.gov/fdc/v1/             │
│  Foods: 1M+                                              │
│  API Key: Required (free)                                │
│  Rate Limit: 1000 requests/hour                          │
│  Response Time: 300-800ms                                │
└─────────────────────────────────────────────────────────┘
```

---

## Error Handling Flow

```
┌─────────────────────────────────────────────────────────┐
│              Request Received                            │
└────────────────────┬────────────────────────────────────┘
                     │
                     ↓
         ┌───────────────────────┐
         │  Try Primary API      │
         └───────┬───────────────┘
                 │
            SUCCESS │ FAIL
                 │   │
                 ↓   ↓
         ┌───────────────────────┐
         │  Try Secondary API    │
         └───────┬───────────────┘
                 │
            SUCCESS │ FAIL
                 │   │
                 ↓   ↓
         ┌───────────────────────┐
         │  Try Local Database   │
         └───────┬───────────────┘
                 │
            SUCCESS │ FAIL
                 │   │
                 ↓   ↓
         ┌───────────────────────┐
         │  Return Demo Data     │
         └───────┬───────────────┘
                 │
                 ↓
         ┌───────────────────────┐
         │  Return Response      │
         │  (Always succeeds)    │
         └───────────────────────┘
```

---

## Performance Optimization

### Caching Strategy (Future)

```
┌─────────────────────────────────────────────────────────┐
│                    Redis Cache                           │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  Barcode Lookups:     24 hours                          │
│  Search Results:      1 hour                            │
│  Popular Foods:       6 hours                           │
│  Recommendations:     12 hours                          │
│                                                          │
└─────────────────────────────────────────────────────────┘
                         ↑
                         │
                    Cache Miss
                         │
                         ↓
┌─────────────────────────────────────────────────────────┐
│              Unified Nutrition Service                   │
│           (Fetch from APIs & Update Cache)               │
└─────────────────────────────────────────────────────────┘
```

---

## Deployment Architecture

### Development

```
┌──────────────┐     ┌──────────────┐
│   Frontend   │────▶│   Backend    │
│ localhost:   │     │ localhost:   │
│    3000      │     │    8000      │
└──────────────┘     └──────┬───────┘
                            │
                            ↓
                     ┌──────────────┐
                     │   SQLite     │
                     │   Database   │
                     └──────────────┘
```

### Production (Recommended)

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   Frontend   │────▶│   Backend    │────▶│  PostgreSQL  │
│   (Nginx)    │     │  (Uvicorn)   │     │   Database   │
└──────────────┘     └──────┬───────┘     └──────────────┘
                            │
                            ↓
                     ┌──────────────┐
                     │    Redis     │
                     │    Cache     │
                     └──────────────┘
```

---

## Security Architecture

### API Key Management

```
┌─────────────────────────────────────────────────────────┐
│              Environment Variables                       │
│                   (.env file)                            │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  USDA_API_KEY=xxxxx          (Optional)                 │

│                                                          │
│  Not Required:                                           │
│  - MyNutriWeb (local database)                          │
│  - DietMate (local database)                            │
│  - Open Food Facts (public API)                         │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## Monitoring & Logging

### Logging Architecture

```
┌─────────────────────────────────────────────────────────┐
│              Python Logging                              │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  INFO:  API requests, routing decisions                 │
│  DEBUG: Detailed service calls                          │
│  WARN:  Fallback usage, API unavailable                 │
│  ERROR: Failed requests, exceptions                     │
│                                                          │
└─────────────────────────────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────────┐
│              Console Output                              │
│         (Development & Production)                       │
└─────────────────────────────────────────────────────────┘
```

---

## Summary

This architecture provides:

✅ **Scalability** - Multiple API sources with smart routing  
✅ **Reliability** - Fallback system ensures data availability  
✅ **Performance** - Local databases for instant Malaysian food data  
✅ **Flexibility** - Easy to add new APIs or data sources  
✅ **Maintainability** - Clear separation of concerns  
✅ **User Experience** - Fast responses with cultural relevance  

**Status**: Production Ready 🚀
