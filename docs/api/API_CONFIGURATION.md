# KawKaw Track - API Configuration Guide

## 🎯 Overview

KawKaw Track uses a streamlined API configuration focused on:
- **Google Gemini AI** - Exclusive AI provider for all features
- **Malaysian Food APIs** - Primary databases for meal scanner
- **International APIs** - Available for analysis only

> **📢 IMPORTANT UPDATE**: This documentation has been superseded by our comprehensive API key configuration guide. For the most up-to-date and detailed instructions, please see [API Key Configuration Guide](./API_KEY_CONFIGURATION_GUIDE.md).

---

## 🤖 AI Services Configuration

### Google Gemini AI (Exclusive)

**Purpose:** All AI-powered features in the application

**API Key:** `AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA`  
**Model:** `gemini-pro`  
**Provider:** Google AI

**Features Powered by Gemini:**
1. ✅ Meal Image Recognition & Analysis
2. ✅ AI Health Buddy Chat
3. ✅ Nutrition Recommendations
4. ✅ Meal Plan Generation
5. ✅ Recipe Suggestions
6. ✅ Emotion Analysis
7. ✅ Health Coaching

**Configuration:**
```env
GEMINI_API_KEY=AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
GEMINI_MODEL=gemini-pro
GEMINI_MAX_TOKENS=2000
GEMINI_TEMPERATURE=0.7
AI_SERVICE_PROVIDER=gemini
```

---

## 🇲🇾 Nutrition API Configuration

### Priority System

#### For Meal Scanner (Primary):
1. **MyNutriWeb 2.0** (First choice)
2. **DietMate Malaysia** (Second choice)
3. ❌ USDA FoodData - NOT used for scanning
4. ❌ Open Food Facts - NOT used for scanning

#### For Analysis (All Available):
1. **MyNutriWeb 2.0** - Malaysian foods
2. **DietMate Malaysia** - Malaysian foods
3. **Open Food Facts** - Packaged foods
4. **USDA FoodData** - International foods

---

## 📊 Malaysian Food APIs (PRIMARY)

### 1. MyNutriWeb 2.0 - Ministry of Health Malaysia

**What is it?**
Official Malaysian food composition database maintained by the Ministry of Health Malaysia.

**Key Features:**
- 🇲🇾 Authentic Malaysian foods (Nasi Lemak, Rendang, Char Kway Teow, etc.)
- 🥘 Traditional recipes with accurate nutrition data
- 🆓 Free to use, no API key required
- 📊 Comprehensive nutrient profiles (24+ nutrients)
- 🔬 Government-verified data

**Food Coverage:**
- Malaysian traditional dishes
- Local ingredients
- Hawker center foods
- Home-cooked meals
- Regional specialties

**Usage in App:**
```python
from services.mynutriweb_service import MyNutriWebService

service = MyNutriWebService()
results = service.search_foods("Nasi Lemak", limit=5)

# Returns:
# - name: Food name in English/Malay
# - calories: Energy (kcal)
# - protein: Protein (g)
# - carbs: Carbohydrates (g)
# - fats: Total fat (g)
# - Plus 20+ other nutrients
```

**Endpoint:** https://myhealthdata.moh.gov.my/  
**API Key:** Not required  
**Rate Limit:** No strict limits (public service)

---

### 2. DietMate Malaysia - Local Food Database

**What is it?**
Malaysian food nutrition database focused on local cuisine and restaurant foods.

**Key Features:**
- 🇲🇾 Malaysian and regional foods
- 🍜 Restaurant and hawker food data
- 🆓 Free to use, no API key required
- 📱 Mobile-optimized responses
- 🏪 Chain restaurant data

**Food Coverage:**
- Local restaurant chains
- Hawker stall favorites
- Street food
- Modern Malaysian fusion
- Regional variations

**Usage in App:**
```python
from services.dietmate_service import DietMateService

service = DietMateService()
results = service.search_foods("Roti Canai", limit=5)

# Returns similar structure to MyNutriWeb
# Focuses on portion sizes common in Malaysia
```

**Endpoint:** Internal database  
**API Key:** Not required  
**Rate Limit:** No strict limits

---

## 🌍 International APIs (ANALYSIS ONLY)

### 3. Open Food Facts - Packaged Foods

**What is it?**
Open database of food products from around the world.

**Key Features:**
- 📦 Barcode scanning support
- 🌍 Global product database
- 🆓 Free to use, no API key required
- 🏷️ Product labels and ingredients
- 🔍 Extensive product information

**Usage:** Analysis and barcode lookups ONLY (not for meal scanner)

**Configuration:**
```env
# No API key needed
# Service automatically available
```

**Usage in App:**
```python
from services.openfoodfacts_service import OpenFoodFactsService

service = OpenFoodFactsService()

# Search by barcode
product = service.get_product_by_barcode("9556213100075")

# Search by name (NOT used in meal scanner)
products = service.search_products("Maggi", limit=5)
```

**Endpoint:** https://world.openfoodfacts.org/api/v0/  
**API Key:** Not required  
**Rate Limit:** 100 requests/minute

---

### 4. USDA FoodData Central - Scientific Database

**What is it?**
U.S. Department of Agriculture's comprehensive food and nutrient database.

**Key Features:**
- 🔬 Scientific nutrient data
- 🌎 International foods and ingredients
- 🔑 Free API key required
- 📊 Detailed nutrition information
- 🥗 Raw ingredients database

**Usage:** Analysis ONLY (not for meal scanner)

**Get API Key:**
https://fdc.nal.usda.gov/api-key-signup.html

**Configuration:**
```env
USDA_API_KEY=your-usda-api-key-here
```

**Usage in App:**
```python
from services.usda_fooddata_service import USDAFoodDataService

service = USDAFoodDataService()

# Search foods (NOT used in meal scanner)
foods = service.search_foods("chicken breast", limit=5)

# Get detailed nutrition
details = service.get_food_details(food_id)
```

**Endpoint:** https://api.nal.usda.gov/fdc/v1/  
**API Key:** Required (free)  
**Rate Limit:** 1000 requests/hour

---

## 🔄 API Routing Logic

### Meal Scanner Flow

```
User scans meal image
        ↓
   Gemini AI analyzes image
        ↓
Identifies food items
        ↓
For each food item:
        ↓
   ┌──────────────────────┐
   │ 1. MyNutriWeb 2.0    │ ← Malaysian food? ✅ DONE
   │    (First Priority)   │
   └──────────────────────┘
           ↓ Not found
   ┌──────────────────────┐
   │ 2. DietMate Malaysia │ ← Malaysian food? ✅ DONE
   │    (Second Priority)  │
   └──────────────────────┘
           ↓ Not found
   ┌──────────────────────┐
   │ ❌ STOP              │ ← Meal scanner only uses
   │ Malaysian APIs only   │   Malaysian databases
   └──────────────────────┘
```

### Analysis Flow (All APIs)

```
User requests nutrition analysis
        ↓
   ┌──────────────────────┐
   │ 1. MyNutriWeb 2.0    │ ← Malaysian food? ✅ DONE
   └──────────────────────┘
           ↓ Not found
   ┌──────────────────────┐
   │ 2. DietMate Malaysia │ ← Malaysian food? ✅ DONE
   └──────────────────────┘
           ↓ Not found
   ┌──────────────────────┐
   │ 3. Open Food Facts   │ ← Barcode/Packaged? ✅ DONE
   └──────────────────────┘
           ↓ Not found
   ┌──────────────────────┐
   │ 4. USDA FoodData     │ ← International food? ✅ DONE
   └──────────────────────┘
           ↓ Not found
   ┌──────────────────────┐
   │ ❌ No data found     │
   └──────────────────────┘
```

---

## ⚙️ Implementation Details

### Backend Service: unified_nutrition_service.py

**Meal Scanner Configuration:**
```python
class UnifiedNutritionService:
    def get_nutrition_for_scanner(self, food_name: str):
        """
        For meal scanner - ONLY Malaysian APIs
        """
        # Priority 1: MyNutriWeb
        result = self.mynutriweb_service.search_foods(food_name)
        if result:
            return result[0]
        
        # Priority 2: DietMate
        result = self.dietmate_service.search_foods(food_name)
        if result:
            return result[0]
        
        # STOP HERE - No other APIs for scanner
        return None
    
    def get_nutrition_for_analysis(self, food_name: str):
        """
        For analysis - ALL APIs available
        """
        # Priority 1: MyNutriWeb
        result = self.mynutriweb_service.search_foods(food_name)
        if result:
            return result[0]
        
        # Priority 2: DietMate
        result = self.dietmate_service.search_foods(food_name)
        if result:
            return result[0]
        
        # Priority 3: Open Food Facts
        result = self.off_service.search_products(food_name)
        if result:
            return result[0]
        
        # Priority 4: USDA
        result = self.usda_service.search_foods(food_name)
        if result:
            return result[0]
        
        return None
```

---

## 🚀 Quick Setup Guide

### Step 1: Environment Configuration

Create `.env` file:
```env
# ================================
# AI SERVICES - GEMINI ONLY
# ================================
GEMINI_API_KEY=AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
GEMINI_MODEL=gemini-pro
AI_SERVICE_PROVIDER=gemini

# ================================
# NUTRITION APIs
# ================================
# Malaysian APIs - No keys needed
# MyNutriWeb 2.0 - Automatic
# DietMate Malaysia - Automatic

# International APIs (Optional for Analysis)
USDA_API_KEY=your-usda-api-key-here

# ================================
# FRONTEND
# ================================
REACT_APP_GEMINI_API_KEY=AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
REACT_APP_GEMINI_MODEL=gemini-pro
REACT_APP_API_URL=http://localhost:8000
```

### Step 2: Install Dependencies

**Backend:**
```bash
cd backend
pip install google-generativeai aiohttp fastapi uvicorn
```

**Frontend:**
```bash
npm install
```

### Step 3: Start Application

**Terminal 1 - Backend:**
```bash
cd backend
python main.py
```

**Terminal 2 - Frontend:**
```bash
npm start
```

---

## ✅ Verification

### Test Gemini API:
```bash
python verify-gemini.py
```

### Test Malaysian APIs:
```python
from services.mynutriweb_service import MyNutriWebService

service = MyNutriWebService()
results = service.search_foods("Nasi Lemak")
print(f"Found {len(results)} Malaysian foods")
```

### Test Meal Scanner Flow:
```python
from services.unified_nutrition_service import UnifiedNutritionService

nutrition = UnifiedNutritionService()

# This will ONLY use Malaysian APIs
result = nutrition.get_nutrition_for_scanner("Rendang")
print(f"Source: {result.get('source')}")  # Should be MyNutriWeb or DietMate
```

---

## 📈 API Usage Statistics

### Current Configuration:
- **Gemini AI:** Unlimited requests (within API limits)
- **MyNutriWeb 2.0:** No strict limits (public service)
- **DietMate Malaysia:** No strict limits (local database)
- **Open Food Facts:** 100 req/min (analysis only)
- **USDA FoodData:** 1000 req/hour (analysis only)

### Rate Limiting:
```env
AI_RATE_LIMIT=100           # Gemini requests/hour
API_FOOD_LIMIT=100          # Food API requests/hour
AI_SERVICE_TIMEOUT=30       # Seconds
```

---

## 🔒 Security & Best Practices

### 1. API Key Management
- ✅ Use environment variables
- ✅ Never commit `.env` files
- ✅ Rotate keys regularly
- ✅ Different keys for dev/prod

### 2. Rate Limiting
- ✅ Implement request throttling
- ✅ Cache frequent queries
- ✅ Monitor usage patterns
- ✅ Set up usage alerts

### 3. Error Handling
```python
try:
    result = gemini_service.analyze_meal(image)
except RateLimitError:
    # Wait and retry
    time.sleep(60)
    result = gemini_service.analyze_meal(image)
except AuthenticationError:
    # Check API key
    log.error("Invalid Gemini API key")
except Exception as e:
    # Generic error handling
    log.error(f"API error: {e}")
```

---

## 🆘 Troubleshooting

### Issue: Malaysian food not detected
**Solution:** 
- Use Malay or English names
- Try variations (e.g., "Nasi Lemak" vs "Nasi lemak")
- Check service logs for API responses

### Issue: Gemini API authentication failed
**Solution:**
```bash
# Verify API key
python -c "import os; print(os.getenv('GEMINI_API_KEY'))"

# Test connection
python verify-gemini.py
```

### Issue: Meal scanner using wrong APIs
**Solution:**
- Check `unified_nutrition_service.py` routing logic
- Verify meal scanner calls `get_nutrition_for_scanner()`
- Check logs for API call sequence

---

## 📚 Additional Resources

### Documentation:
- `API_SETUP.md` - Detailed setup guide
- `GEMINI_MIGRATION_COMPLETE.md` - Migration documentation
- `MALAYSIAN_FOOD_API_GUIDE.md` - Malaysian API details

### Tools:
- `setup-gemini.bat` - Automatic configuration script
- `verify-gemini.py` - API verification script

### Support:
- Check backend logs: `backend/logs/`
- Run diagnostics: `python verify-gemini.py`
- Review error messages in console

---

## 🎯 Summary

✅ **AI Services:** Google Gemini AI ONLY  
✅ **Meal Scanner:** Malaysian APIs ONLY (MyNutriWeb + DietMate)  
✅ **Analysis:** All APIs available (prioritizing Malaysian)  
✅ **No OpenRouter:** Completely removed  
✅ **No OpenAI:** Not used  

**Result:** Streamlined, efficient API configuration focused on Malaysian food accuracy and Google Gemini AI excellence.

---

**Last Updated:** January 2025  
**Configuration Version:** 2.0  
**Status:** ✅ Active & Verified