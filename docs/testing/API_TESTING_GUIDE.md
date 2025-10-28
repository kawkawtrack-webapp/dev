# 🧪 API Testing Guide - Nutrition Services

## Quick Start

### 1. Test Python Services Directly

```bash
cd backend
python test_nutrition_apis.py
```

This will test:
- ✅ Open Food Facts (works immediately, no key needed)
- ⚠️ USDA FoodData (needs free API key)
- ✅ Unified Service (combines all APIs)

---

## 2. Test API Endpoints

### Start Backend Server
```bash
cd backend
python main.py
```

Server runs at: `http://localhost:8000`

---

## 📡 API Endpoints

### 1. Search Nutrition Data (Smart Routing)

**Endpoint:** `POST /api/food/search-nutrition`

**Example:**
```bash
curl -X POST "http://localhost:8000/api/food/search-nutrition?query=chicken%20breast&food_type=fresh"
```

**Parameters:**
- `query` (required): Food name
- `barcode` (optional): Product barcode
- `food_type` (optional): `packaged`, `fresh`, `generic`, `restaurant`
- `portion_grams` (optional): Portion size in grams

**Response:**
```json
{
  "success": true,
  "data": {
    "name": "Chicken, broilers or fryers, breast, meat only, cooked, roasted",
    "nutrition": {
      "calories": 165,
      "protein": 31,
      "carbohydrates": 0,
      "fat": 3.6,
      "fiber": 0,
      "sodium": 0.074
    },
    "source": "USDA FoodData Central",
    "confidence": 0.95
  }
}
```

---

### 2. Search All Sources

**Endpoint:** `GET /api/food/search-all/{query}`

**Example:**
```bash
curl "http://localhost:8000/api/food/search-all/banana?limit=10"
```

**Response:**
```json
{
  "success": true,
  "count": 15,
  "sources": ["Open Food Facts", "USDA FoodData Central"],
  "results": [
    {
      "name": "Banana, raw",
      "nutrition": {...},
      "source": "USDA FoodData Central"
    },
    {
      "name": "Chiquita Banana",
      "brand": "Chiquita",
      "nutrition": {...},
      "source": "Open Food Facts"
    }
  ]
}
```

---

### 3. Barcode Lookup

**Endpoint:** `GET /api/food/barcode/{barcode}`

**Example:**
```bash
curl "http://localhost:8000/api/food/barcode/3017620422003"
```

**Response:**
```json
{
  "success": true,
  "product": {
    "name": "Nutella",
    "brand": "Ferrero",
    "barcode": "3017620422003",
    "nutrition": {
      "calories": 539,
      "protein": 6.3,
      "carbohydrates": 57.5,
      "fat": 30.9
    },
    "nutriscore_grade": "E",
    "allergens": ["Milk", "Nuts"],
    "source": "Open Food Facts"
  }
}
```

---

### 4. Compare Foods

**Endpoint:** `POST /api/food/compare-foods`

**Example:**
```bash
curl -X POST "http://localhost:8000/api/food/compare-foods" \
  -H "Content-Type: application/json" \
  -d '["chicken breast", "salmon", "tofu"]'
```

**Response:**
```json
{
  "success": true,
  "count": 3,
  "comparison": [
    {
      "name": "Chicken breast",
      "nutrition": {...}
    },
    {
      "name": "Salmon",
      "nutrition": {...}
    },
    {
      "name": "Tofu",
      "nutrition": {...}
    }
  ]
}
```

---

### 5. Original Product Endpoint (Open Food Facts Only)

**Endpoint:** `GET /api/food/product/{barcode}`

**Example:**
```bash
curl "http://localhost:8000/api/food/product/737628064502"
```

---

## 🧪 Test with Postman

### Import Collection

Create a new Postman collection with these requests:

**1. Search Chicken (Fresh)**
```
POST http://localhost:8000/api/food/search-nutrition
Params:
  - query: chicken breast
  - food_type: fresh
```

**2. Search Coca Cola (Packaged)**
```
POST http://localhost:8000/api/food/search-nutrition
Params:
  - query: coca cola
  - food_type: packaged
```

**3. Search with Portion**
```
POST http://localhost:8000/api/food/search-nutrition
Params:
  - query: rice
  - portion_grams: 150
```

**4. Barcode Lookup**
```
GET http://localhost:8000/api/food/barcode/3017620422003
```

**5. Search All Sources**
```
GET http://localhost:8000/api/food/search-all/apple
Params:
  - limit: 10
```

---

## 🔍 Test Barcodes

Try these real product barcodes:

| Product | Barcode | Expected Result |
|---------|---------|-----------------|
| Nutella | 3017620422003 | ✅ Found |
| Coca Cola | 5449000000996 | ✅ Found |
| Snickers | 040000514626 | ✅ Found |
| Oreo | 044000032326 | ✅ Found |
| Red Bull | 9002490100070 | ✅ Found |

---

## 🐛 Troubleshooting

### Issue: "USDA API key not configured"

**Solution:**
1. Get free API key: https://fdc.nal.usda.gov/api-key-signup.html
2. Add to `backend/.env`:
   ```
   USDA_API_KEY=your_key_here
   ```
3. Restart backend server

---

### Issue: "No nutrition data found"

**Possible causes:**
1. Food name too specific or misspelled
2. All APIs failed to find the food
3. Network/internet issue

**Solutions:**
- Try simpler food names: "chicken" instead of "grilled organic chicken breast"
- Check internet connection
- Verify API keys are correct

---

### Issue: "Rate limit exceeded"

**Solution:**
- Wait a few minutes
- USDA free tier: 1000 requests/hour
- Open Food Facts: No rate limit


---

## 📊 Expected Response Times

| API | Average Response Time |
|-----|----------------------|
| Open Food Facts | 200-500ms |
| USDA FoodData | 300-800ms |

| Unified Service | 300-1000ms (depends on routing) |

---

## ✅ Success Checklist

- [ ] Backend server running on port 8000
- [ ] Open Food Facts working (no key needed)
- [ ] USDA API key configured (optional but recommended)
- [ ] Can search for foods by name
- [ ] Can lookup products by barcode
- [ ] Can search across all sources
- [ ] Response times are acceptable
- [ ] Error handling works properly

---

## 🚀 Integration with Meal Scanner

Once APIs are working, integrate with your meal scanner:

```javascript
// In MealScannerPage.jsx
const enhanceWithNutritionData = async (detectedFoods) => {
  const enhanced = await Promise.all(
    detectedFoods.map(async (food) => {
      try {
        const response = await fetch(
          `http://localhost:8000/api/food/search-nutrition?` +
          `query=${encodeURIComponent(food.name)}&` +
          `food_type=${food.category || 'generic'}&` +
          `portion_grams=${food.estimated_portion_grams || 100}`
        );
        
        const data = await response.json();
        
        if (data.success) {
          return {
            ...food,
            nutrition: data.data.nutrition,
            source: data.data.source,
            enhanced: true
          };
        }
        
        return food;
      } catch (error) {
        console.error('Nutrition lookup failed:', error);
        return food;
      }
    })
  );
  
  return enhanced;
};
```

---

## 📝 Next Steps

1. ✅ Test all endpoints with curl/Postman
2. ✅ Get USDA API key (free, takes 2 minutes)
3. ✅ Verify nutrition data accuracy
4. ✅ Integrate with frontend meal scanner
5. ✅ Add barcode scanning feature (optional)
6. ✅ Monitor API usage and response times

---

**Need help?** Check the logs:
```bash
# Backend logs
tail -f backend/logs/app.log

# Or run with verbose logging
cd backend
DEBUG=True python main.py
```
