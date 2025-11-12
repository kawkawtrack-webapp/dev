# Environment Configuration Update Guide

## 📋 Required Changes to env.example

This document outlines the necessary updates to standardize API key configuration across the KawKaw Track application.

---

## 🔧 Changes Needed for env.example

### 1. Standardize Gemini API Key Variables

**Current Issues**:
- Multiple variable names for the same key
- Inconsistent model names
- Frontend/backend mismatch

**Required Changes**:

```env
# ================================
# AI SERVICES - GOOGLE GEMINI (REQUIRED)
# ================================
# Standardized API key for both frontend and backend
GEMINI_API_KEY=AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
GEMINI_MODEL=gemini-2.0-flash
GEMINI_MAX_TOKENS=2000
GEMINI_TEMPERATURE=0.7

# AI Service Settings
AI_SERVICE_PROVIDER=gemini
AI_SERVICE_TIMEOUT=30
AI_RATE_LIMIT=100
```

**Remove or Update**:
```env
# REMOVE these duplicate entries:
# REACT_APP_GEMINI_API_KEY=AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
# REACT_APP_GEMINI_MODEL=gemini-2.5-flash
```

### 2. Clarify Optional API Keys

```env
# ================================
# OPTIONAL NUTRITION APIS
# ================================
# USDA FoodData Central - For international foods only (NOT meal scanner)
USDA_API_KEY=your-usda-api-key-here

# Malaysian APIs - No keys required
# MyNutriWeb 2.0 - Automatic (Ministry of Health Malaysia)
# DietMate Malaysia - Automatic (Local database)
```

### 3. Update Application Settings

```env
# ================================
# APPLICATION SETTINGS
# ================================
NODE_ENV=development
REACT_APP_API_URL=http://localhost:8000
REACT_APP_API_TIMEOUT=30000

# Authentication & Security
SECRET_KEY=your-super-secret-jwt-key-change-this-immediately
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## 🔄 Frontend Configuration Changes

### Update src/services/geminiService.js

**Current Code (Line 9-11)**:
```javascript
const GEMINI_API_KEY = import.meta.env.VITE_GEMINI_API_KEY;
const GEMINI_MODEL =
  import.meta.env.VITE_GEMINI_MODEL || "gemini-2.0-flash";
```

**Updated Code**:
```javascript
const GEMINI_API_KEY = import.meta.env.GEMINI_API_KEY;
const GEMINI_MODEL =
  import.meta.env.GEMINI_MODEL || "gemini-2.0-flash";
```

### Update vite.config.js

**Add to configuration**:
```javascript
export default defineConfig({
  // ... existing config
  define: {
    'process.env': process.env
  }
})
```

---

## 🔧 Backend Configuration Updates

### Verify All Services Use Standard Variables

**Check these files use `GEMINI_API_KEY`**:
- `backend/services/ai_ml/gemini_service.py`
- `backend/services/ai_ml/gemini_meal_recognition.py`
- `backend/services/ai_ml/gemini_malaysian_integration.py`
- All agent services in `backend/services/agents/`

**Standard initialization pattern**:
```python
def __init__(self):
    self.api_key = os.getenv("GEMINI_API_KEY")
    self.model_name = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
    
    if not self.api_key:
        raise ValueError("GEMINI_API_KEY environment variable is required")
```

---

## 📝 Complete Updated env.example

```env
# KawKaw Track - Environment Configuration Template
# Copy this file to .env and fill in your actual values

# ================================
# APPLICATION SETTINGS
# ================================
NODE_ENV=development
REACT_APP_NAME=KawKaw Track
REACT_APP_VERSION=1.0.0

# ================================
# API CONFIGURATION
# ================================
REACT_APP_API_URL=http://localhost:8000
REACT_APP_API_TIMEOUT=30000

# ================================
# AUTHENTICATION & SECURITY
# ================================
# JWT Secret Key (CHANGE THIS IN PRODUCTION!)
SECRET_KEY=your-super-secret-jwt-key-change-this-immediately
ACCESS_TOKEN_EXPIRE_MINUTES=30

# ================================
# AI SERVICES - GOOGLE GEMINI (REQUIRED)
# ================================
# Standardized API key for both frontend and backend
GEMINI_API_KEY=AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
GEMINI_MODEL=gemini-2.0-flash
GEMINI_MAX_TOKENS=2000
GEMINI_TEMPERATURE=0.7

# AI Service Settings
AI_SERVICE_PROVIDER=gemini
AI_SERVICE_TIMEOUT=30
AI_RATE_LIMIT=100

# ================================
# OPTIONAL NUTRITION APIS
# ================================
# USDA FoodData Central - For international foods only (NOT meal scanner)
USDA_API_KEY=your-usda-api-key-here

# Malaysian APIs - No keys required
# MyNutriWeb 2.0 - Automatic (Ministry of Health Malaysia)
# DietMate Malaysia - Automatic (Local database)

# ================================
# DATABASE
# ================================
DATABASE_URL=sqlite:///./kawkaw_track.db
DB_ECHO=false

# ================================
# CORS & SECURITY
# ================================
CORS_ORIGINS=http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000
ALLOWED_HOSTS=localhost,127.0.0.1

# ================================
# RATE LIMITING
# ================================
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_WINDOW=3600
API_EMOTION_LIMIT=50
API_FOOD_LIMIT=100
API_AI_CHAT_LIMIT=30

# ================================
# FEATURE FLAGS
# ================================
FEATURE_EMOTION_DETECTION=true
FEATURE_FOOD_SCANNER=true
FEATURE_AI_COACHING=true
FEATURE_COMMUNITY=true
FEATURE_REWARDS=true
FEATURE_NOTIFICATIONS=true

# ================================
# LOGGING & MONITORING
# ================================
LOG_LEVEL=INFO
LOG_FILE=./logs/app.log
ENABLE_DEBUG_LOGS=false

# ================================
# NOTES
# ================================
# 1. Never commit actual .env files to version control
# 2. Use strong, unique passwords and API keys
# 3. Rotate secrets regularly
# 4. Use different values for development, staging, and production
# 5. This application uses Google Gemini AI exclusively for all AI features
```

---

## ✅ Implementation Steps

1. **Update env.example** with the standardized configuration above
2. **Update frontend service** to use `GEMINI_API_KEY` instead of `VITE_GEMINI_API_KEY`
3. **Update vite.config.js** to expose environment variables
4. **Verify all backend services** use `GEMINI_API_KEY`
5. **Test configuration** with verification scripts
6. **Update documentation** to reflect changes

---

## 🧪 Verification Commands

After implementing changes:

```bash
# Test backend can read new variables
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('Gemini Key:', os.getenv('GEMINI_API_KEY')[:20] + '...')"

# Test frontend can read new variables (in browser console)
console.log('Gemini Key:', import.meta.env.GEMINI_API_KEY?.substring(0, 20) + '...');

# Run integration test
python backend/test_langchain_integration.py
```

---

## 📚 Related Documentation

- [API Key Configuration Guide](./API_KEY_CONFIGURATION_GUIDE.md)
- [API Configuration Checklist](./API_CONFIGURATION_CHECKLIST.md)
- [API Key Troubleshooting](./API_KEY_TROUBLESHOOTING.md)

---

**Status**: 🔄 Ready for Implementation  
**Priority**: High - Resolves frontend/backend inconsistencies  
**Impact**: Affects all AI functionality in the application