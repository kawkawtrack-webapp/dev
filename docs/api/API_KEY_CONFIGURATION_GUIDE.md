# KawKaw Track - Comprehensive API Key Configuration Guide

## 🎯 Overview

This guide provides comprehensive instructions for configuring API keys across the KawKaw Track application, addressing current inconsistencies and establishing a standardized approach for secure API key management.

---

## 🔍 Current Configuration Issues Identified

### Issue 1: Inconsistent Environment Variable Naming
- **Frontend**: Currently using `VITE_GEMINI_API_KEY` in [`geminiService.js`](../../src/services/geminiService.js:9)
- **Backend**: Using `GEMINI_API_KEY` in multiple services
- **Environment Example**: Shows both `REACT_APP_GEMINI_API_KEY` and `GEMINI_API_KEY`

### Issue 2: Model Name Inconsistencies
- **Frontend**: Defaulting to `gemini-2.0-flash` in [`geminiService.js`](../../src/services/geminiService.js:11)
- **Backend**: Using `gemini-2.5-flash` in [`env.example`](../../env.example:29)
- **Documentation**: References `gemini-pro` in existing docs

### Issue 3: Missing API Key Validation
- No unified validation mechanism across frontend and backend
- Inconsistent error handling for missing API keys

---

## 🔑 Required API Keys

### 1. Google Gemini API (Primary - REQUIRED)

**Purpose**: All AI-powered features including:
- Meal image recognition and analysis
- AI health coaching and chat
- Personalized recommendations
- Emotion analysis
- Recipe suggestions

**Configuration**:
```env
# Backend
GEMINI_API_KEY=your-gemini-api-key-here
GEMINI_MODEL=gemini-2.0-flash

# Frontend (after standardization)
GEMINI_API_KEY=your-gemini-api-key-here
GEMINI_MODEL=gemini-2.0-flash
```

**How to Get API Key**:
1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated key
5. Add to your environment configuration

**Rate Limits**:
- Free tier: 60 requests per minute, 1,500 requests per day
- Paid tier: Higher limits available

---

## 🌍 Optional API Keys

### 1. USDA FoodData Central (Optional)

**Purpose**: International food database for analysis only (NOT used in meal scanner)

**Configuration**:
```env
USDA_API_KEY=your-usda-api-key-here
```

**How to Get API Key**:
1. Visit [USDA FoodData API](https://fdc.nal.usda.gov/api-key-signup.html)
2. Fill out the registration form
3. Verify your email
4. Copy the API key

**Rate Limits**: 1,000 requests per hour

---

## 🇲🇾 Malaysian Food APIs (No Keys Required)

### 1. MyNutriWeb 2.0
- **Provider**: Ministry of Health Malaysia
- **Purpose**: Primary Malaysian food database for meal scanner
- **API Key**: Not required
- **Endpoint**: https://myhealthdata.moh.gov.my/

### 2. DietMate Malaysia
- **Provider**: Local Malaysian food database
- **Purpose**: Secondary Malaysian food database for meal scanner
- **API Key**: Not required
- **Type**: Internal database

---

## 📋 Step-by-Step Configuration

### Step 1: Environment File Setup

1. **Copy the environment template**:
   ```bash
   cp env.example .env
   ```

2. **Edit the `.env` file** with your actual API keys:
   ```env
   # ================================
   # AI SERVICES - GOOGLE GEMINI (REQUIRED)
   # ================================
   GEMINI_API_KEY=your-actual-gemini-api-key-here
   GEMINI_MODEL=gemini-2.0-flash
   GEMINI_MAX_TOKENS=2000
   GEMINI_TEMPERATURE=0.7

   # ================================
   # OPTIONAL NUTRITION APIS
   # ================================
   USDA_API_KEY=your-usda-api-key-here  # Optional, for international foods

   # ================================
   # APPLICATION SETTINGS
   # ================================
   NODE_ENV=development
   REACT_APP_API_URL=http://localhost:8000
   SECRET_KEY=your-super-secret-jwt-key-change-this-immediately
   ```

### Step 2: Frontend Configuration

1. **Update Vite configuration** to expose environment variables:
   ```javascript
   // vite.config.js
   export default defineConfig({
     // ... other config
     define: {
       'process.env': process.env
     }
   })
   ```

2. **Update frontend service** to use standardized environment variables:
   ```javascript
   // src/services/geminiService.js
   const GEMINI_API_KEY = import.meta.env.GEMINI_API_KEY;
   const GEMINI_MODEL = import.meta.env.GEMINI_MODEL || "gemini-2.0-flash";
   ```

### Step 3: Backend Configuration

1. **Ensure backend services** are using the correct environment variables:
   ```python
   # All backend services should use:
   api_key = os.getenv("GEMINI_API_KEY")
   model_name = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
   ```

### Step 4: Verification

1. **Test backend API key**:
   ```bash
   cd backend
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('Gemini Key:', os.getenv('GEMINI_API_KEY')[:20] + '...')"
   ```

2. **Test frontend API key** (in browser console):
   ```javascript
   console.log('Gemini Key:', import.meta.env.GEMINI_API_KEY?.substring(0, 20) + '...');
   ```

3. **Run API verification script**:
   ```bash
   python backend/test_langchain_integration.py
   ```

---

## ✅ Configuration Checklist

### Required Configuration
- [ ] Google Gemini API key configured in `.env`
- [ ] Same API key accessible from both frontend and backend
- [ ] Model name consistent across frontend and backend
- [ ] Environment variables properly loaded

### Optional Configuration
- [ ] USDA API key configured (if international food analysis needed)
- [ ] Rate limiting configured appropriately
- [ ] Error handling implemented

### Security Verification
- [ ] `.env` file added to `.gitignore`
- [ ] No API keys hardcoded in source files
- [ ] Different keys for development and production
- [ ] API key rotation plan in place

---

## 🔒 Security Best Practices

### 1. API Key Management
- ✅ **Never commit** `.env` files to version control
- ✅ **Use different keys** for development, staging, and production
- ✅ **Rotate keys regularly** (recommended every 90 days)
- ✅ **Monitor usage** and set up alerts for unusual activity

### 2. Environment Security
```bash
# Add to .gitignore
.env
.env.local
.env.development
.env.production
```

### 3. Production Deployment
```env
# Production environment variables
GEMINI_API_KEY=your-production-gemini-key
GEMINI_MODEL=gemini-2.0-flash
NODE_ENV=production
DEBUG=false
```

---

## 🧪 Testing Procedures

### 1. API Connectivity Test
```python
# backend/test_api_connection.py
import os
from services.gemini_service import GeminiService

def test_gemini_connection():
    try:
        service = GeminiService()
        response = service.chat_completion("Hello, test message")
        print("✅ Gemini API connection successful")
        return True
    except Exception as e:
        print(f"❌ Gemini API connection failed: {e}")
        return False

if __name__ == "__main__":
    test_gemini_connection()
```

### 2. Frontend API Test
```javascript
// src/utils/testApi.js
import geminiService from '../services/geminiService';

export const testGeminiAPI = async () => {
  try {
    const response = await geminiService.chatCompletion("Test message");
    console.log("✅ Frontend Gemini API working:", response);
    return true;
  } catch (error) {
    console.error("❌ Frontend Gemini API failed:", error);
    return false;
  }
};
```

### 3. End-to-End Meal Scanner Test
```python
# backend/test_meal_scanner.py
from services.unified_nutrition_service import UnifiedNutritionService

def test_meal_scanner():
    nutrition = UnifiedNutritionService()
    result = nutrition.get_nutrition_for_scanner("Nasi Lemak")
    
    if result:
        print("✅ Meal scanner working with Malaysian APIs")
        print(f"Source: {result.get('source')}")
        return True
    else:
        print("❌ Meal scanner failed")
        return False
```

---

## 🆘 Troubleshooting Guide

### Issue 1: "API key not found" Error
**Symptoms**: Authentication errors, 403 responses

**Solutions**:
1. Check `.env` file exists in root directory
2. Verify `GEMINI_API_KEY` is set correctly
3. Restart both frontend and backend servers
4. Check for typos in variable names

```bash
# Debug command
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('Key found:', bool(os.getenv('GEMINI_API_KEY')))"
```

### Issue 2: "Rate limit exceeded" Error
**Symptoms**: 429 responses, service temporarily unavailable

**Solutions**:
1. Wait for rate limit to reset (check API documentation)
2. Implement request throttling
3. Upgrade to paid tier if needed
4. Cache frequent requests

```env
# Rate limiting configuration
AI_RATE_LIMIT=50  # Reduce if hitting limits
AI_SERVICE_TIMEOUT=60  # Increase timeout
```

### Issue 3: Frontend/Backend Key Mismatch
**Symptoms**: Frontend works but backend fails, or vice versa

**Solutions**:
1. Ensure both use same environment variable name
2. Check Vite configuration for frontend
3. Verify backend is loading `.env` file
4. Test both independently

### Issue 4: Model Not Found Error
**Symptoms**: 404 errors when accessing specific model

**Solutions**:
1. Verify model name spelling
2. Check if model is available in your region
3. Use default model: `gemini-2.0-flash`
4. Update model name in both frontend and backend

---

## 🔄 Configuration Workflow

```mermaid
graph TD
    A[Start Configuration] --> B[Get Gemini API Key]
    B --> C[Copy env.example to .env]
    C --> D[Configure .env with API Keys]
    D --> E[Update Frontend Service]
    E --> F[Update Backend Services]
    F --> G[Run Verification Tests]
    G --> H{Tests Pass?}
    H -->|Yes| I[Configuration Complete]
    H -->|No| J[Troubleshoot Issues]
    J --> K[Check Common Issues]
    K --> L[Fix Configuration]
    L --> G
```

---

## 📚 Additional Resources

### Documentation Links
- [Google Gemini API Documentation](https://ai.google.dev/docs)
- [USDA FoodData API Documentation](https://fdc.nal.usda.gov/api-guide.html)
- [MyNutriWeb 2.0](https://myhealthdata.moh.gov.my/)

### Tools and Scripts
- `backend/test_langchain_integration.py` - API integration test
- `backend/verify-gemini.py` - Gemini API verification
- `setup-gemini.bat` - Windows automatic setup script

### Support
- Check logs: `backend/logs/` for detailed error messages
- Run diagnostics: `python backend/verify-gemini.py`
- Review console output for frontend errors

---

## 📈 Maintenance Checklist

### Monthly
- [ ] Review API usage statistics
- [ ] Check for any API deprecations
- [ ] Verify rate limits are appropriate

### Quarterly
- [ ] Rotate API keys
- [ ] Update documentation if needed
- [ ] Review security practices

### As Needed
- [ ] Update model versions
- [ ] Add new API integrations
- [ ] Troubleshoot reported issues

---

## 🎯 Summary

This configuration guide establishes:
- ✅ **Standardized naming**: `GEMINI_API_KEY` for both frontend and backend
- ✅ **Consistent model**: `gemini-2.0-flash` across the application
- ✅ **Clear separation**: Required vs optional API keys
- ✅ **Security practices**: Environment variable management
- ✅ **Testing procedures**: Verification at each step
- ✅ **Troubleshooting guide**: Common issues and solutions

Following this guide ensures consistent, secure, and maintainable API key configuration across the KawKaw Track application.

---

**Last Updated**: January 2025  
**Configuration Version**: 3.0  
**Status**: ✅ Active & Verified