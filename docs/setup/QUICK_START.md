# KawKaw Track - Quick Start Guide

## 🚀 Get Started in 5 Minutes

This guide will get you up and running with KawKaw Track using Google Gemini AI and Malaysian food APIs.

---

## ✅ Prerequisites

Before you begin, ensure you have:

- **Node.js** 14+ installed
- **Python** 3.8+ installed
- **npm** or **yarn** package manager
- **pip** Python package manager
- Internet connection

---

## 🎯 Quick Setup (Automatic)

### Windows Users:

```batch
# Run the automatic setup script
setup-gemini.bat
```

This will:
- ✅ Create `.env` file with Gemini configuration
- ✅ Install all backend dependencies
- ✅ Install all frontend dependencies
- ✅ Verify your setup

### Manual Setup:

If automatic setup doesn't work, follow these steps:

---

## 📋 Step 1: Clone & Navigate

```bash
# If you haven't already
git clone <your-repo-url>
cd KKT-Test-1
```

---

## 🔑 Step 2: Configure Environment

Create a `.env` file in the root directory:

```bash
# Copy the example file
cp env.example .env
```

Your `.env` should contain:

```env
# ================================
# AI SERVICES - GOOGLE GEMINI ONLY
# ================================
GEMINI_API_KEY=AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
GEMINI_MODEL=gemini-pro
GEMINI_MAX_TOKENS=2000
GEMINI_TEMPERATURE=0.7

# ================================
# FRONTEND CONFIGURATION
# ================================
REACT_APP_GEMINI_API_KEY=AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
REACT_APP_GEMINI_MODEL=gemini-pro
REACT_APP_API_URL=http://localhost:8000

# ================================
# APPLICATION SETTINGS
# ================================
AI_SERVICE_PROVIDER=gemini
SECRET_KEY=your-secret-key-change-in-production
DEBUG=true
DATABASE_URL=sqlite:///./kawkaw_track.db

# ================================
# CORS & SECURITY
# ================================
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

---

## 📦 Step 3: Install Dependencies

### Backend Dependencies:

```bash
cd backend
pip install -r requirements.txt
cd ..
```

Key packages installed:
- `google-generativeai` - Gemini AI
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `sqlalchemy` - Database ORM
- `pillow` - Image processing

### Frontend Dependencies:

```bash
npm install
```

Key packages installed:
- `@google/generative-ai` - Gemini AI client
- `react` - UI framework
- `react-router-dom` - Routing
- `tailwindcss` - Styling

---

## ✅ Step 4: Verify Setup

Run the verification script:

```bash
python verify-gemini.py
```

Expected output:
```
✓ PASS: Environment Variables
✓ PASS: Dependencies
✓ PASS: OpenRouter Cleanup
✓ PASS: API Connection

🎉 SUCCESS! Gemini AI is properly configured and working!
```

If any checks fail, see the [Troubleshooting](#-troubleshooting) section below.

---

## 🎬 Step 5: Start the Application

### Terminal 1 - Start Backend:

```bash
cd backend
python main.py
```

You should see:
```
🚀 Starting KawKaw Track API v1.0.0
✅ Database tables created/verified
✅ Upload directory ensured: C:\...\uploads
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Terminal 2 - Start Frontend:

```bash
npm start
```

You should see:
```
Compiled successfully!

You can now view kawkawtrack-project in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.x.x:3000
```

---

## 🎉 Step 6: Access the Application

Open your browser and navigate to:

```
http://localhost:3000
```

### Try These Features:

1. **📸 Meal Scanner**
   - Click "Food Scanner" in the navigation
   - Upload a food image or use your camera
   - Get instant nutrition analysis using Gemini AI

2. **🤖 AI Buddy**
   - Click the chat icon
   - Ask health and nutrition questions
   - Get personalized advice from Gemini AI

3. **📊 Dashboard**
   - View your nutrition tracking
   - See meal history
   - Check wellness metrics

4. **🇲🇾 Malaysian Food**
   - Scanner prioritizes Malaysian food databases
   - Try: "Nasi Lemak", "Rendang", "Roti Canai"
   - Accurate nutrition data from MyNutriWeb & DietMate

---

## 🧪 Test the Features

### Test 1: AI Chat

1. Navigate to AI Buddy
2. Type: "What's a healthy breakfast?"
3. Expect: Gemini AI response with nutrition advice

### Test 2: Meal Scanner

1. Go to Food Scanner
2. Upload an image of Malaysian food
3. Expect: Detailed nutrition analysis with Malaysian food names

### Test 3: Food Search

1. Open Dashboard
2. Search for "Nasi Lemak"
3. Expect: Results from Malaysian databases first

---

## 🇲🇾 Malaysian Food Database

### Priority System:

**For Meal Scanner:**
1. ✅ MyNutriWeb 2.0 (Ministry of Health Malaysia)
2. ✅ DietMate Malaysia (Local database)
3. ❌ Other APIs not used

**For Analysis:**
1. MyNutriWeb 2.0 - Malaysian foods
2. DietMate Malaysia - Malaysian foods
3. Open Food Facts - Packaged foods
4. USDA FoodData - International foods

### Supported Malaysian Foods:

- **Rice Dishes:** Nasi Lemak, Nasi Goreng, Nasi Dagang
- **Noodles:** Laksa, Mee Goreng, Char Kway Teow
- **Curries:** Rendang, Ayam Percik, Asam Pedas
- **Breads:** Roti Canai, Roti Tissue, Roti Telur
- **Desserts:** Cendol, Kuih, Ais Kacang
- **Drinks:** Teh Tarik, Milo, Air Kelapa

---

## 📱 API Endpoints

Once running, you can access:

### Backend API:
- **Base URL:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/ping

### Key Endpoints:
- `POST /api/food/scan-meal` - Upload and analyze meal
- `GET /api/nutrition/search` - Search nutrition data
- `GET /api/malaysian/search/{query}` - Search Malaysian foods
- `POST /auth/register` - Create account
- `POST /auth/login` - User login

---

## 🔧 Configuration

### Change AI Model:

Edit `.env`:
```env
GEMINI_MODEL=gemini-pro  # Default
# OR
GEMINI_MODEL=gemini-1.5-pro  # More advanced (if available)
```

### Adjust Rate Limiting:

```env
AI_RATE_LIMIT=100  # Requests per hour
AI_SERVICE_TIMEOUT=30  # Seconds
```

### Enable Debug Mode:

```env
DEBUG=true
LOG_LEVEL=DEBUG
```

---

## 🐛 Troubleshooting

### Issue: "API key not found"

**Solution:**
```bash
# Check if .env exists
ls -la .env

# If not, create it:
cp env.example .env

# Edit with your API key
notepad .env  # Windows
nano .env     # Linux/Mac
```

### Issue: "Module not found" errors

**Backend:**
```bash
cd backend
pip install -r requirements.txt
```

**Frontend:**
```bash
npm install
```

### Issue: "Port already in use"

**Backend (Port 8000):**
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

**Frontend (Port 3000):**
```bash
# Kill the process and restart
# OR change port in package.json
PORT=3001 npm start
```

### Issue: "Gemini API authentication failed"

**Solution:**
```bash
# Verify API key is correct
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print(os.getenv('GEMINI_API_KEY'))"

# Should output: AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA

# If not, edit .env with correct key
```

### Issue: "Malaysian food not detected"

**Solution:**
- Use Malay or English names (e.g., "Nasi Lemak" not "coconut rice")
- Be specific with food names
- Check logs: `backend/logs/app.log`

### Issue: Database errors

**Solution:**
```bash
cd backend
# Delete old database
rm kawkaw_track.db

# Restart backend (will create new DB)
python main.py
```

---

## 📚 Additional Resources

### Documentation:
- [API Configuration Guide](./API_CONFIGURATION.md) - Detailed API setup
- [API Setup Guide](./API_SETUP.md) - Step-by-step configuration
- [Migration Guide](./GEMINI_MIGRATION_COMPLETE.md) - Migration details

### External Resources:
- [Google Gemini Docs](https://ai.google.dev/docs)
- [MyNutriWeb Portal](https://myhealthdata.moh.gov.my/)
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [React Docs](https://react.dev/)

---

## 🎓 Next Steps

### Learn More:

1. **Explore the Code:**
   - Backend: `backend/services/` - AI and nutrition services
   - Frontend: `src/components/` - React components
   - Configuration: `backend/config.py` - App settings

2. **Customize Features:**
   - Add more Malaysian foods
   - Adjust AI temperature for creativity
   - Configure rate limits
   - Add new API endpoints

3. **Deploy to Production:**
   - Set up PostgreSQL database
   - Configure production environment
   - Set up reverse proxy (nginx)
   - Enable HTTPS/SSL

### Join the Community:

- Report issues on GitHub
- Contribute improvements
- Share Malaysian food data
- Help with documentation

---

## ⚡ Quick Commands Reference

### Daily Development:

```bash
# Start backend
cd backend && python main.py

# Start frontend (new terminal)
npm start

# Run tests
pytest backend/tests/

# Check logs
tail -f backend/logs/app.log

# Verify setup
python verify-gemini.py
```

### Database Management:

```bash
cd backend

# Initialize database
python init_db.py

# Add demo data
python seed_db.py

# Check database
python check_db.py
```

### Cleanup:

```bash
# Clear node modules
rm -rf node_modules
npm install

# Clear Python cache
cd backend
find . -type d -name __pycache__ -exec rm -rf {} +

# Reset database
rm backend/kawkaw_track.db
cd backend && python main.py
```

---

## 🆘 Getting Help

### Common Questions:

**Q: Do I need an API key?**
A: Yes, but it's already provided in the `.env.example` file. Just copy it to `.env`.

**Q: Is this free to use?**
A: Yes, Gemini API has a free tier with generous limits.

**Q: Can I use my own Gemini API key?**
A: Yes, get one from https://makersuite.google.com/app/apikey

**Q: Does it work offline?**
A: No, it requires internet for AI and nutrition APIs.

**Q: How accurate is Malaysian food data?**
A: Very accurate - it uses official Malaysian government databases.

### Need More Help?

- Check the [Troubleshooting](#-troubleshooting) section above
- Review `API_CONFIGURATION.md` for detailed setup
- Run `python verify-gemini.py` for diagnostics
- Check backend logs in `backend/logs/`

---

## ✅ Success Checklist

Before you start developing, ensure:

- [x] `.env` file created with Gemini API key
- [x] Backend dependencies installed
- [x] Frontend dependencies installed
- [x] `verify-gemini.py` passes all checks
- [x] Backend running on port 8000
- [x] Frontend running on port 3000
- [x] Can access http://localhost:3000
- [x] Can see API docs at http://localhost:8000/docs
- [x] AI chat works
- [x] Meal scanner works

---

## 🎉 You're Ready!

Congratulations! You now have:

✅ Google Gemini AI for meal recognition and chat  
✅ Malaysian food databases for accurate local nutrition  
✅ International food databases for broader coverage  
✅ Complete nutrition tracking application  
✅ AI-powered health coaching  

**Start building amazing features!** 🚀

---

**Last Updated:** January 2025  
**Version:** 2.0.0  
**Status:** ✅ Ready for Development

**Need help?** Check the documentation or run `python verify-gemini.py`
