# 🚀 KawKaw Track - Quick Start Guide

## ✅ Your Environment is Ready!

All API keys have been configured and the project has been restructured for optimal performance.

---

## 🔑 Configured API Keys

### Google Gemini (Primary AI Service)
- **API Key:** `AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw`
- **Model:** `gemini-pro`
- **Status:** ✅ Active

---

## 🎯 3-Step Setup (5 Minutes)

### Step 1: Create Environment Files

#### Create Root `.env` File

Create a file named `.env` in the root directory (`KKT-Test/.env`):

```env
# KawKaw Track - Environment Configuration

# Application
NODE_ENV=development
REACT_APP_API_URL=http://localhost:8000
DEBUG=true

# Google Gemini
GEMINI_API_KEY=AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw
REACT_APP_GEMINI_API_KEY=AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw

# AI Settings
AI_SERVICE_PROVIDER=gemini
AI_RATE_LIMIT=100

# Security
SECRET_KEY=dev-secret-change-in-production

# Database
DATABASE_URL=sqlite:///./kawkaw_track.db

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

#### Create Backend `.env` File

Create a file named `.env` in the backend directory (`KKT-Test/backend/.env`):

```env
# KawKaw Track Backend Configuration

DEBUG=True

# Gemini
GEMINI_API_KEY=AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw

# AI Settings
AI_SERVICE_PROVIDER=gemini
AI_SERVICE_TIMEOUT=30

# Security
SECRET_KEY=backend-secret-change-in-production

# Database
DATABASE_URL=sqlite:///./kawkaw_track.db

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

### Step 2: Install Dependencies

```bash
# Install frontend dependencies
npm install

# Install backend dependencies
cd backend
pip install -r requirements.txt
cd ..
```

### Step 3: Start the Application

**Open 2 terminals:**

**Terminal 1 - Frontend:**
```bash
npm start
```
Access at: http://localhost:3000

**Terminal 2 - Backend:**
```bash
cd backend
python main.py
```
Access API docs at: http://localhost:8000/docs

---

## ✨ Test Your Setup

### Quick API Test

**In Browser Console (http://localhost:3000):**
```javascript
// Check if APIs are configured
console.log('Gemini:', process.env.REACT_APP_GEMINI_API_KEY ? '✅' : '❌');
```

### Test AI Features

1. **Open the app** at http://localhost:3000
2. **Navigate to AI Buddy** page
3. **Send a test message:** "Hello, introduce yourself"
4. **Check response** - should get AI-generated reply

---

## 📁 Project Structure

```
KKT-Test/
├── .env                          ← CREATE THIS (root config)
├── backend/
│   ├── .env                      ← CREATE THIS (backend config)
│   ├── main.py                   ← Main API server
│   ├── config.py                 ← Configuration
│   └── services/
│       └── gemini_service.py ← AI service
├── src/
│   ├── services/
│   │   └── geminiService.js  ← Frontend AI service
│   └── pages/
│       └── AIBuddyPage.jsx       ← Try this page first
└── package.json
```

---

## 🎯 What Can You Do Now?

### Try These Features:

1. **🤖 AI Buddy Chat**
   - Navigate to AI Buddy page
   - Ask health and nutrition questions
   - Get personalized advice

2. **🍽️ Meal Analysis**
   - Go to Meal Tracking
   - Describe or upload a meal
   - Get nutritional breakdown

3. **💪 Health Coaching**
   - Ask about fitness goals
   - Get workout recommendations
   - Receive personalized tips

4. **📊 Recipe Suggestions**
   - Enter available ingredients
   - Get recipe ideas
   - View nutritional info

---

## 🛠️ Using the AI Services

### Frontend Example (React)

```javascript
import geminiService from './services/geminiService';

// Simple chat
const response = await geminiService.chatCompletion(
  "How can I eat healthier?"
);

// Meal analysis
const analysis = await geminiService.analyzeMeal(
  "Chicken breast, rice, and broccoli"
);

// Health coaching
const advice = await geminiService.healthCoaching(
  "I want to lose 5kg in 2 months",
  { age: 30, weight: 75, height: 170 }
);
```

### Backend Example (Python)

```python
from services.gemini_service import get_gemini_service

service = get_gemini_service()

# Chat completion
response = await service.chat_completion("Hello!")

# Meal analysis
analysis = await service.analyze_meal("Grilled salmon with quinoa")

# Health coaching
advice = await service.health_coaching("Need workout tips")
```

---

## 🚨 Common Issues & Quick Fixes

### Issue: "API key not configured"
**Fix:** Make sure you created both `.env` files (root and backend)

### Issue: Backend won't start
**Fix:** 
```bash
cd backend
pip install -r requirements.txt
python main.py
```

### Issue: Frontend shows connection error
**Fix:** 
- Check backend is running on port 8000
- Verify CORS_ORIGINS in backend/.env includes your frontend URL

### Issue: "Module not found"
**Fix:**
```bash
npm install
cd backend && pip install -r requirements.txt
```

---

## 📚 Documentation

- **Full API Setup:** See `API_SETUP.md`
- **Project Structure:** See `../architecture/PROJECT_STRUCTURE.md`
- **Complete Setup:** See `SETUP_SUMMARY.md`
- **Environment Template:** See `env.example`

---

## 🎓 Next Steps

1. ✅ Create `.env` files (most important!)
2. ✅ Install dependencies
3. ✅ Start both servers
4. ✅ Test AI Buddy feature
5. ✅ Explore other features
6. ✅ Customize for your needs

---

## 💡 Pro Tips

- **Development:** Keep `DEBUG=true` for detailed logs
- **Testing:** Use free tier models (already configured)
- **Logs:** Check `backend/logs/app.log` for issues
- **Browser Console:** Check for errors and API responses
- **API Docs:** Visit http://localhost:8000/docs for interactive API testing

---

## 🎉 You're All Set!

Your KawKaw Track environment is configured with:
- ✅ Google Gemini API
- ✅ Restructured codebase
- ✅ Professional logging
- ✅ Error handling
- ✅ Rate limiting

**Just create those 2 `.env` files and you're ready to code! 🚀**

---

**Need Help?**
- Check `SETUP_SUMMARY.md` for detailed troubleshooting
- Review `API_SETUP.md` for comprehensive API documentation
- Check browser console and backend logs for errors

**Status:** ✅ Ready for Development
**Version:** 1.0.0
**Last Updated:** 2024

Happy Coding! 💻✨