# KawKaw Track - API Setup Guide

## Overview
KawKaw Track uses Google Gemini AI exclusively for all AI-powered features. This guide will help you configure the APIs correctly.

> **📢 IMPORTANT UPDATE**: This documentation has been superseded by our comprehensive API key configuration guide. For the most up-to-date and detailed instructions, please see [API Key Configuration Guide](../api/API_KEY_CONFIGURATION_GUIDE.md).

---

## 🤖 AI Services

### Google Gemini AI (Primary & Only)
KawKaw Track uses Google Gemini AI for all AI-powered features including:
- Meal image recognition and analysis
- AI health coaching and chat
- Personalized recommendations
- Emotion analysis
- Recipe suggestions

**Model:** `gemini-pro`  
**Provider:** Google AI

---

## 🔑 API Keys Configuration

### Your Pre-Configured API Keys

#### Google Gemini API
```
API Key: AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
Model: gemini-pro
```

---

## 📋 Environment Setup

### Step 1: Copy Environment Template

```bash
cp env.example .env
```

### Step 2: Configure Your .env File

Create or edit `.env` in the root directory:

```env
# ================================
# AI SERVICES - Google Gemini Only
# ================================
GEMINI_API_KEY=AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
GEMINI_MODEL=gemini-pro
GEMINI_MAX_TOKENS=2000
GEMINI_TEMPERATURE=0.7

# React App Config (Frontend)
REACT_APP_GEMINI_API_KEY=AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
REACT_APP_GEMINI_MODEL=gemini-pro

# ================================
# APPLICATION SETTINGS
# ================================
NODE_ENV=development
REACT_APP_API_URL=http://localhost:8000
SECRET_KEY=your-secret-key-change-in-production
DEBUG=true
AI_SERVICE_PROVIDER=gemini

# ================================
# NUTRITION APIs
# ================================
# Malaysian Food Databases (Primary for Meal Scanner)
# MyNutriWeb 2.0 - Official Malaysian food database (No API key needed)
# DietMate Malaysia - Malaysian food nutrition data (No API key needed)

# International Databases (Analysis Only)
USDA_API_KEY=your-usda-api-key-here
# Open Food Facts - No API key needed (free)

# ================================
# DATABASE
# ================================
DATABASE_URL=sqlite:///./kawkaw_track.db

# ================================
# OTHER SETTINGS
# ================================
AI_SERVICE_TIMEOUT=30
AI_RATE_LIMIT=100
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

---

## 🇲🇾 Nutrition API Configuration

### Malaysian Food APIs (Primary for Meal Scanner)

#### 1. MyNutriWeb 2.0
**What is it?**
Official Malaysian food composition database by the Ministry of Health Malaysia.

**Features:**
- 🇲🇾 Malaysian local foods (Nasi Lemak, Rendang, Roti Canai, etc.)
- 🥘 Traditional recipes with authentic nutrition data
- 🆓 Free to use, no API key required
- 📊 Comprehensive nutrient profiles

**Usage in App:**
- 🔍 Primary database for meal scanner
- 🍽️ Malaysian food identification
- 📈 Nutrition analysis for local dishes

#### 2. DietMate Malaysia
**What is it?**
Malaysian food nutrition database with focus on local cuisine.

**Features:**
- 🇲🇾 Malaysian and regional foods
- 🍜 Restaurant and hawker food data
- 🆓 Free to use, no API key required
- 📱 Mobile-friendly data

**Usage in App:**
- 🔍 Secondary database for meal scanner
- 🍽️ Alternative Malaysian food source
- 📊 Nutrition details for local meals

---

### International APIs (Analysis Only)

#### 3. USDA FoodData Central
**What is it?**
U.S. Department of Agriculture's comprehensive food database.

**Features:**
- 🌎 International foods and ingredients
- 🔬 Scientific nutrient data
- 🔑 Requires free API key
- 📊 Detailed nutrition information

**Get API Key:**
https://fdc.nal.usda.gov/api-key-signup.html

**Usage in App:**
- 📊 Used for analysis only (NOT for meal scanner)
- 🌍 International food lookups
- 🔬 Detailed nutrient analysis

#### 4. Open Food Facts
**What is it?**
Open database of food products from around the world.

**Features:**
- 📦 Barcode scanning for packaged foods
- 🌍 Global product database
- 🆓 Free to use, no API key required
- 🏷️ Product information and ingredients

**Usage in App:**
- 📊 Used for analysis only (NOT for meal scanner)
- 📦 Barcode product lookups
- 🔍 Packaged food information

---

## 🚀 Quick Start

### Automatic Setup (Recommended)

#### Windows:
```bash
setup-gemini.bat
```

This will:
- Create `.env` file with Gemini configuration
- Install backend dependencies
- Install frontend dependencies
- Verify setup

### Manual Setup

#### 1. Install Backend Dependencies
```bash
cd backend
pip install -r requirements.txt
```

Required packages:
- `google-generativeai==0.3.2` - Google Gemini AI
- `aiohttp==3.9.1` - Async HTTP client
- `fastapi==0.104.1` - Web framework
- `pillow==10.1.0` - Image processing

#### 2. Install Frontend Dependencies
```bash
npm install
```

Required packages:
- `@google/generative-ai@^0.24.1` - Google Gemini AI
- `react@^18.2.0` - React framework

---

## ✅ Verification

### Test Gemini API Connection

#### Quick Test (Python):
```bash
python verify-gemini.py
```

#### Manual Test (Python):
```python
import google.generativeai as genai
import os

# Configure API
genai.configure(api_key="AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA")

# Create model
model = genai.GenerativeModel('gemini-pro')

# Test generation
response = model.generate_content("Say hello!")
print("✅ Gemini API Working:", response.text)
```

#### Manual Test (JavaScript):
```javascript
import { GoogleGenerativeAI } from "@google/generative-ai";

const genAI = new GoogleGenerativeAI("AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA");
const model = genAI.getGenerativeModel({ model: "gemini-pro" });

const result = await model.generateContent("Say hello!");
console.log("✅ Gemini API Working:", result.response.text());
```

### Check Environment Variables

#### Frontend (Browser Console):
```javascript
console.log('Gemini Key:', process.env.REACT_APP_GEMINI_API_KEY?.substring(0, 20) + '...');
```

#### Backend (Python):
```bash
cd backend
python -c "import os; print('Gemini:', os.getenv('GEMINI_API_KEY')[:20] + '...')"
```

---

## 💻 API Service Usage

### Frontend Usage



#### Using Gemini Service:
```javascript
import geminiService from './services/geminiService';

// Meal analysis
const analysis = await geminiService.analyzeMeal(
  "Nasi Lemak with chicken rendang and sambal"
);

// Health coaching
const advice = await geminiService.healthCoaching(
  "What are good protein sources?",
  { age: 30, goals: ["muscle gain"] }
);

// Generate meal plan
const plan = await geminiService.generateMealPlan(
  ["high-protein", "malaysian"],
  2000,
  7
);
```

### Backend Usage

#### Meal Recognition:
```python
from services.gemini_meal_recognition import GeminiMealRecognitionService

service = GeminiMealRecognitionService()

# Analyze meal image
with open('meal.jpg', 'rb') as f:
    image_data = f.read()
    
result = service.analyze_meal_image(image_data)
print(result)
```

#### Nutrition Lookup (Malaysian Food Priority):
```python
from services.unified_nutrition_service import UnifiedNutritionService

nutrition = UnifiedNutritionService()

# Automatically uses Malaysian APIs first for meal scanner
result = nutrition.get_nutrition_data(
    food_name="Nasi Lemak",
    food_type="malaysian"
)
print(result)
```

---

## 🎯 Malaysian Food Priority System

### Meal Scanner Flow:
1. **MyNutriWeb 2.0** (First Priority) - Malaysian foods
2. **DietMate Malaysia** (Second Priority) - Malaysian foods
3. **Not used for scanner** - USDA and Open Food Facts

### Analysis Flow (All APIs Available):
1. **MyNutriWeb 2.0** - Malaysian foods
2. **DietMate Malaysia** - Malaysian foods  
3. **Open Food Facts** - Packaged/barcode items
4. **USDA FoodData** - International foods

This ensures Malaysian users get accurate local food data when scanning meals.

---

## 🔧 Troubleshooting

### ❌ "API key not found" or "Authentication error"

**Solution:**
1. Check `.env` file exists in root directory
2. Verify `GEMINI_API_KEY` is set correctly
3. Restart both frontend and backend servers

```bash
# Check if key is loaded
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print(os.getenv('GEMINI_API_KEY')[:20])"
```

### ❌ "Rate limit exceeded"

**Solution:**
1. Wait a few minutes before retrying
2. Adjust `AI_RATE_LIMIT` in `.env`:
```env
AI_RATE_LIMIT=50  # Reduce if hitting limits
AI_SERVICE_TIMEOUT=60  # Increase timeout
```

### ❌ "Model not found" error

**Solution:**
Make sure you're using the correct model name:
```env
GEMINI_MODEL=gemini-pro
# NOT gemini-1.5-flash or other models
```

### ❌ "CORS error" when calling API

**Solution:**
Update CORS origins in `.env`:
```env
CORS_ORIGINS=http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000
```

### ❌ Malaysian food not being detected

**Solution:**
1. Use Malay or English food names
2. Be specific (e.g., "Nasi Lemak" instead of "rice")
3. Check UnifiedNutritionService logs for API responses

---

## 📊 API Usage Monitoring

### Check Usage Stats

#### Frontend:
```javascript
import { getUsageStats } from './services/geminiService';
console.log(getUsageStats());
```

#### Backend:
```python
from services.gemini_meal_recognition import GeminiMealRecognitionService

service = GeminiMealRecognitionService()
# Service automatically tracks requests
```

### Rate Limiting
- Frontend: 100 requests/hour (configurable)
- Backend: 100 requests/hour (configurable)
- Gemini API: 60 requests/minute (free tier)

---

## 🔐 Security Best Practices

### 1. API Key Security
- ✅ Never commit `.env` files to git
- ✅ Use environment variables
- ✅ Rotate keys regularly
- ❌ Never hardcode API keys in source code

### 2. Production Setup
```env
# Use different keys for production
GEMINI_API_KEY=your-production-key-here
SECRET_KEY=strong-random-secret-key
DEBUG=false
NODE_ENV=production
```

### 3. Rate Limiting
Configure appropriate limits:
```env
AI_RATE_LIMIT=50
API_EMOTION_LIMIT=30
API_FOOD_LIMIT=50
API_AI_CHAT_LIMIT=20
```

---

## 📈 Gemini API Pricing

### Free Tier
- 60 requests per minute
- 1,500 requests per day
- Free for development and testing

### Paid Tier
- Higher rate limits
- Priority access
- Production use

Check current pricing: https://ai.google.dev/pricing

---

## 🌟 Best Practices

### 1. Optimize API Calls
- Cache frequent requests
- Batch operations when possible
- Use appropriate temperature settings

### 2. Error Handling
```javascript
try {
  const response = await geminiService.analyzeMeal(description);
  // Handle success
} catch (error) {
  if (error.message.includes('429')) {
    // Rate limit - wait and retry
  } else if (error.message.includes('403')) {
    // Auth error - check API key
  }
}
```

### 3. Configuration Management
```env
# Development
GEMINI_TEMPERATURE=0.7  # More creative

# Production  
GEMINI_TEMPERATURE=0.3  # More consistent
```

---

## 📚 Additional Resources

### Gemini AI Documentation
- Official Docs: https://ai.google.dev/docs
- API Reference: https://ai.google.dev/api
- Python SDK: https://github.com/google/generative-ai-python
- JavaScript SDK: https://github.com/google/generative-ai-js

### Malaysian Food APIs
- MyNutriWeb: https://myhealthdata.moh.gov.my/
- DietMate: Local database (no external docs)

### Support
- Check `GEMINI_MIGRATION_COMPLETE.md` for migration details
- Run `verify-gemini.py` to check configuration
- Check logs in `backend/logs/` for issues

---

## 🎉 You're All Set!

Your KawKaw Track application is now configured to use:
- ✅ Google Gemini AI (Exclusive AI provider)
- ✅ Malaysian Food APIs (Primary for meal scanner)
- ✅ International APIs (Analysis only)

Start the application:
```bash
# Terminal 1 - Backend
cd backend
python main.py

# Terminal 2 - Frontend  
npm start
```

Visit: http://localhost:3000

Happy tracking! 🚀🇲🇾