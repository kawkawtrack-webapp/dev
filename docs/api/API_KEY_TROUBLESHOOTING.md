# KawKaw Track - API Key Troubleshooting Guide

## 🚨 Common API Key Issues & Solutions

This guide provides detailed solutions for common API key configuration issues in KawKaw Track.

---

## 🔑 Google Gemini API Issues

### Issue 1: "API key not found" or "Authentication failed"

**Symptoms**:
- Error: "403: Invalid API key"
- Error: "Authentication error"
- Frontend shows "CRITICAL: Gemini API key is missing"

**Diagnostic Steps**:
```bash
# 1. Check if .env file exists
ls -la .env

# 2. Check if API key is set
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('Key found:', bool(os.getenv('GEMINI_API_KEY')))"

# 3. Check first 20 characters of key
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('Key:', os.getenv('GEMINI_API_KEY', 'NOT_FOUND')[:20] + '...')"
```

**Solutions**:

1. **Create .env file**:
   ```bash
   cp env.example .env
   ```

2. **Add API key to .env**:
   ```env
   GEMINI_API_KEY=your-actual-gemini-api-key-here
   ```

3. **Verify key format**:
   - Gemini keys start with `AIzaSy`
   - Length should be ~39 characters
   - No extra spaces or quotes

4. **Restart servers**:
   ```bash
   # Stop and restart both frontend and backend
   # Frontend: Ctrl+C then npm run dev
   # Backend: Ctrl+C then python main.py
   ```

### Issue 2: "Rate limit exceeded"

**Symptoms**:
- Error: "429: Too many requests"
- Error: "Rate limit exceeded"
- Service temporarily unavailable

**Immediate Solutions**:
1. **Wait for reset** (usually 1 minute for Gemini)
2. **Reduce request frequency**:
   ```env
   # In .env file
   AI_RATE_LIMIT=30  # Reduce from default 100
   AI_SERVICE_TIMEOUT=60  # Increase timeout
   ```

3. **Implement caching** (if not already):
   ```javascript
   // Frontend caching example
   const cache = new Map();
   
   async function cachedGeminiCall(prompt) {
     const key = prompt.substring(0, 100); // First 100 chars as key
     if (cache.has(key)) {
       return cache.get(key);
     }
     const result = await geminiService.chatCompletion(prompt);
     cache.set(key, result);
     return result;
   }
   ```

**Long-term Solutions**:
1. **Upgrade to paid tier** for higher limits
2. **Implement request queuing**
3. **Use batch operations** when possible

### Issue 3: "Model not found" Error

**Symptoms**:
- Error: "404: Model not found"
- Error: "Invalid model name"

**Solutions**:
1. **Check model name spelling**:
   ```env
   # Correct model names
   GEMINI_MODEL=gemini-2.0-flash
   # GEMINI_MODEL=gemini-pro  # Also valid
   ```

2. **Verify model availability**:
   - Check [Google AI Models](https://ai.google.dev/models)
   - Some models may be region-restricted

3. **Update both frontend and backend**:
   ```javascript
   // Frontend - src/services/geminiService.js
   const GEMINI_MODEL = import.meta.env.GEMINI_MODEL || "gemini-2.0-flash";
   ```

   ```python
   # Backend - services/gemini_service.py
   model_name = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
   ```

---

## 🔧 Frontend/Backend Configuration Issues

### Issue 4: Frontend Can't Access API Key

**Symptoms**:
- Frontend shows `undefined` for API key
- Browser console: `import.meta.env.GEMINI_API_KEY` is `undefined`

**Diagnostic Steps**:
```javascript
// In browser console
console.log('All env vars:', import.meta.env);
console.log('Gemini key:', import.meta.env.GEMINI_API_KEY);
```

**Solutions**:

1. **Check Vite configuration**:
   ```javascript
   // vite.config.js
   export default defineConfig({
     // ... other config
     define: {
       'process.env': process.env
     }
   })
   ```

2. **Restart Vite dev server**:
   ```bash
   # Stop with Ctrl+C
   # Restart with
   npm run dev
   ```

3. **Use correct variable name**:
   ```javascript
   // Correct - after standardization
   const GEMINI_API_KEY = import.meta.env.GEMINI_API_KEY;
   
   // Incorrect - old naming
   // const GEMINI_API_KEY = import.meta.env.VITE_GEMINI_API_KEY;
   // const GEMINI_API_KEY = import.meta.env.REACT_APP_GEMINI_API_KEY;
   ```

### Issue 5: Backend Can't Access API Key

**Symptoms**:
- Backend logs: "GEMINI_API_KEY environment variable is required"
- Python returns `None` for `os.getenv("GEMINI_API_KEY")`

**Diagnostic Steps**:
```python
# In Python REPL
import os
from dotenv import load_dotenv
load_dotenv()
print("Key:", os.getenv("GEMINI_API_KEY"))
print("Keys starting with GEMINI:", [k for k in os.environ.keys() if k.startswith("GEMINI")])
```

**Solutions**:

1. **Install python-dotenv**:
   ```bash
   pip install python-dotenv
   ```

2. **Load .env in application**:
   ```python
   # At the top of main.py or service files
   from dotenv import load_dotenv
   load_dotenv()
   ```

3. **Check .env file location**:
   - Must be in project root directory
   - Must be readable by application

4. **Check file permissions**:
   ```bash
   ls -la .env
   chmod 600 .env  # If needed
   ```

---

## 🌐 Network and Connectivity Issues

### Issue 6: "Network error" or "Failed to fetch"

**Symptoms**:
- Error: "Network connection failed"
- Error: "Failed to fetch"
- Timeout errors

**Diagnostic Steps**:
```bash
# Test internet connectivity
ping google.com

# Test API endpoint directly
curl -H "Content-Type: application/json" \
     -d '{"contents":[{"parts":[{"text":"Hello"}]}]}' \
     -X POST \
     "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key=YOUR_API_KEY"
```

**Solutions**:

1. **Check internet connection**
2. **Verify firewall settings**:
   - Port 443 (HTTPS) must be open
   - Allow connections to `generativelanguage.googleapis.com`

3. **Check proxy settings**:
   ```bash
   # If behind corporate proxy
   export HTTP_PROXY=http://proxy.company.com:8080
   export HTTPS_PROXY=http://proxy.company.com:8080
   ```

4. **Increase timeout**:
   ```env
   AI_SERVICE_TIMEOUT=60  # Increase from default 30
   ```

---

## 🇲🇾 Malaysian Food API Issues

### Issue 7: Malaysian Food Not Found

**Symptoms**:
- Meal scanner returns "No data found"
- Malaysian foods not being recognized

**Diagnostic Steps**:
```python
# Test Malaysian APIs directly
from services.mynutriweb_service import MyNutriWebService
from services.dietmate_service import DietMateService

# Test MyNutriWeb
mynutri = MyNutriWebService()
results = mynutri.search_foods("Nasi Lemak")
print("MyNutriWeb results:", len(results))

# Test DietMate
dietmate = DietMateService()
results = dietmate.search_foods("Nasi Lemak")
print("DietMate results:", len(results))
```

**Solutions**:

1. **Try different food names**:
   - "Nasi Lemak" vs "Nasi lemak" (case sensitivity)
   - "Roti Canai" vs "Roti canai"
   - Try both Malay and English names

2. **Check API routing logic**:
   ```python
   # Verify unified_nutrition_service.py
   def get_nutrition_for_scanner(self, food_name: str):
       # Should try MyNutriWeb first, then DietMate
       # Should NOT try USDA or Open Food Facts for scanner
   ```

3. **Check service logs** for API responses

---

## 🔒 Security Issues

### Issue 8: API Key Exposed in Code

**Symptoms**:
- API key visible in browser source
- API key committed to git repository

**Solutions**:

1. **Remove hardcoded keys**:
   ```javascript
   // BAD - Hardcoded key
   const API_KEY = "AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA";
   
   // GOOD - Environment variable
   const API_KEY = import.meta.env.GEMINI_API_KEY;
   ```

2. **Remove from git history**:
   ```bash
   # Remove sensitive data from history
   git filter-branch --force --index-filter \
     'git rm --cached --ignore-unmatch filename-with-key.js' \
     --prune-empty --tag-name-filter cat -- --all
   ```

3. **Add to .gitignore**:
   ```gitignore
   .env
   .env.local
   .env.production
   ```

---

## 🧪 Advanced Troubleshooting

### Debug Mode Configuration

Enable detailed logging for troubleshooting:

```env
# In .env file
DEBUG=true
LOG_LEVEL=DEBUG
ENABLE_DEBUG_LOGS=true
```

### Test Scripts

Create comprehensive test script:

```python
# debug_api_keys.py
import os
import sys
from dotenv import load_dotenv

def check_api_keys():
    print("=== API Key Configuration Check ===\n")
    
    # Load environment
    load_dotenv()
    
    # Check Gemini API Key
    gemini_key = os.getenv("GEMINI_API_KEY")
    print(f"GEMINI_API_KEY: {'✅ Found' if gemini_key else '❌ Missing'}")
    if gemini_key:
        print(f"  Length: {len(gemini_key)} characters")
        print(f"  Starts with AIzaSy: {'✅' if gemini_key.startswith('AIzaSy') else '❌'}")
    
    # Check Model
    model = os.getenv("GEMINI_MODEL")
    print(f"GEMINI_MODEL: {'✅ ' + model if model else '❌ Missing'}")
    
    # Check USDA Key (optional)
    usda_key = os.getenv("USDA_API_KEY")
    print(f"USDA_API_KEY: {'✅ Found' if usda_key else '⚠️ Optional - Not Set'}")
    
    # Test API connection
    if gemini_key:
        print("\n=== Testing API Connection ===")
        try:
            import google.generativeai as genai
            genai.configure(api_key=gemini_key)
            model = genai.GenerativeModel(model or 'gemini-2.0-flash')
            response = model.generate_content("Test message")
            print("✅ Gemini API connection successful")
        except Exception as e:
            print(f"❌ Gemini API connection failed: {e}")

if __name__ == "__main__":
    check_api_keys()
```

### Frontend Debug Script

```javascript
// debug-api-keys.js - Run in browser console
function debugApiKeys() {
  console.log("=== Frontend API Key Debug ===");
  
  // Check environment variables
  console.log("Environment Variables:");
  console.log("  GEMINI_API_KEY:", import.meta.env.GEMINI_API_KEY ? "✅ Found" : "❌ Missing");
  console.log("  GEMINI_MODEL:", import.meta.env.GEMINI_MODEL || "❌ Missing");
  
  // Check service initialization
  try {
    const geminiService = window.geminiService;
    if (geminiService) {
      console.log("✅ Gemini service initialized");
      console.log("  Model:", geminiService.model);
      console.log("  API Key set:", !!geminiService.apiKey);
    } else {
      console.log("❌ Gemini service not initialized");
    }
  } catch (e) {
    console.error("Error checking service:", e);
  }
  
  // Test API call
  if (window.geminiService && import.meta.env.GEMINI_API_KEY) {
    console.log("\n=== Testing API Call ===");
    window.geminiService.chatCompletion("Test message")
      .then(response => console.log("✅ API call successful:", response.substring(0, 100) + "..."))
      .catch(error => console.error("❌ API call failed:", error));
  }
}

// Run debug
debugApiKeys();
```

---

## 📞 Getting Help

### When to Ask for Help
- You've tried all solutions above
- Error messages are unclear
- Multiple services are failing
- Security concerns about exposed keys

### Information to Provide
1. **Exact error messages**
2. **Steps you've already tried**
3. **Current configuration** (sanitized)
4. **Environment details** (OS, Node/Python versions)
5. **Debug output** from test scripts

### Contact Channels
- **Development Team**: [team-contact]
- **Security Team**: [security-contact] for key exposure
- **API Providers**: 
  - Google AI: [support link]
  - USDA: [support link]

---

## 📋 Prevention Checklist

To avoid future issues:
- [ ] Regularly rotate API keys
- [ ] Monitor usage and set alerts
- [ ] Keep documentation updated
- [ ] Test configuration changes in staging
- [ ] Implement proper error handling
- [ ] Use different keys for different environments
- [ ] Regular security audits

---

**Last Updated**: January 2025  
**Version**: 1.0  
**Next Review**: Monthly or as needed