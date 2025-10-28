# 🔧 KawKaw Track - Troubleshooting Guide

## Quick Fix - Unable to Run

If you're getting errors when trying to start the application, follow these steps:

---

## ✅ Step 1: Run the Automatic Startup Script

**Windows Users:**
```batch
START-APP.bat
```

This script will:
- ✅ Check if Node.js and Python are installed
- ✅ Create .env files automatically with your API keys
- ✅ Install missing dependencies
- ✅ Start both frontend and backend servers

**Just double-click `START-APP.bat` and it will do everything for you!**

---

## 🚨 Common Errors & Solutions

### Error: "Node.js is not installed"

**Solution:**
1. Download Node.js from: https://nodejs.org/
2. Install version 14 or higher
3. Restart your terminal
4. Run `START-APP.bat` again

---

### Error: "Python is not installed"

**Solution:**
1. Download Python from: https://www.python.org/
2. Install version 3.8 or higher
3. ✅ Check "Add Python to PATH" during installation
4. Restart your terminal
5. Run `START-APP.bat` again

---

### Error: "npm ERR!" or dependency errors

**Solution:**
```bash
# Delete node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

Or on Windows:
```batch
rmdir /s /q node_modules
del package-lock.json
npm install
```

---

### Error: "Module not found" in Python

**Solution:**
```bash
cd backend
pip install -r requirements.txt
```

Or if you have multiple Python versions:
```bash
python -m pip install -r requirements.txt
```

---

### Error: "Port 3000 is already in use"

**Solution:**

**Option 1:** Kill the process using port 3000
```bash
# Windows
netstat -ano | findstr :3000
taskkill /PID <PID_NUMBER> /F

# Mac/Linux
lsof -ti:3000 | xargs kill -9
```

**Option 2:** Use a different port
Edit `package.json` and change the start script:
```json
"start": "PORT=3001 react-scripts start"
```

---

### Error: "Port 8000 is already in use"

**Solution:**

**Option 1:** Kill the process
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F

# Mac/Linux
lsof -ti:8000 | xargs kill -9
```

**Option 2:** Change backend port
Edit `backend/main.py` at the bottom:
```python
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8001, reload=True)
```
Then update `.env`:
```
REACT_APP_API_URL=http://localhost:8001
```

---

### Error: "API key not configured" or API errors

**Solution:**

Make sure your .env files have the correct API keys:

**Root .env file:**
```env
OPENROUTER_API_KEY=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
REACT_APP_OPENROUTER_API_KEY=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
GEMINI_API_KEY=AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw
REACT_APP_GEMINI_API_KEY=AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw
```

**Backend .env file:**
```env
OPENROUTER_API_KEY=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
GEMINI_API_KEY=AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw
```

After updating, **restart both servers**.

---

### Error: Frontend can't connect to backend (CORS error)

**Solution:**

Check `backend/.env` has correct CORS settings:
```env
CORS_ORIGINS=http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000
```

Restart backend server after making changes.

---

### Error: "Failed to compile" in React

**Solution:**

1. **Clear cache and reinstall:**
```bash
rm -rf node_modules package-lock.json
npm cache clean --force
npm install
```

2. **Check for syntax errors** in any files you modified

3. **Restart the dev server:**
```bash
npm start
```

---

### Error: Database errors

**Solution:**

Delete and recreate the database:
```bash
cd backend
rm kawkaw_track.db
rm kkt_test.db
python init_db.py
```

---

### Error: Import errors in Python (ModuleNotFoundError)

**Solution:**

Install missing packages:
```bash
cd backend

# Install specific package
pip install <package-name>

# Or reinstall all requirements
pip install -r requirements.txt --force-reinstall
```

---

## 🔍 Diagnostic Checklist

Run through this checklist if you're having issues:

- [ ] Node.js installed? (`node --version`)
- [ ] npm installed? (`npm --version`)
- [ ] Python installed? (`python --version`)
- [ ] `.env` file exists in root directory?
- [ ] `backend/.env` file exists?
- [ ] API keys present in both .env files?
- [ ] Frontend dependencies installed? (`node_modules` folder exists)
- [ ] Backend dependencies installed? (`pip list | grep fastapi`)
- [ ] Port 3000 available?
- [ ] Port 8000 available?
- [ ] Both servers running?

---

## 📝 Manual Startup (If Script Fails)

If `START-APP.bat` doesn't work, start manually:

**Terminal 1 - Backend:**
```bash
cd backend
python main.py
```

Wait for this message:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Terminal 2 - Frontend:**
```bash
npm start
```

Wait for this message:
```
Compiled successfully!
You can now view kawkawtrack-project in the browser.
Local: http://localhost:3000
```

Then open your browser to: http://localhost:3000

---

## 🔧 Reset Everything (Nuclear Option)

If nothing else works, complete reset:

```bash
# Stop all Node and Python processes
# On Windows: Use Task Manager to end node.exe and python.exe

# Delete everything
rm -rf node_modules
rm -rf backend/__pycache__
rm -rf backend/venv
rm package-lock.json
rm backend/kawkaw_track.db
rm backend/kkt_test.db

# Reinstall everything
npm install
cd backend
pip install -r requirements.txt
cd ..

# Run startup script
START-APP.bat
```

---

## 🆘 Still Not Working?

### Check These Files:

1. **Package.json** - Make sure it exists and has scripts
2. **backend/main.py** - Make sure it exists
3. **backend/requirements.txt** - Make sure it exists
4. **.env files** - Make sure they have your API keys

### Get More Info:

1. **Check browser console** (F12) for frontend errors
2. **Check terminal output** for backend errors
3. **Check logs:**
   - `backend/logs/app.log` (if it exists)
   - Browser console (F12 → Console tab)

### Test Individual Components:

**Test Backend:**
```bash
cd backend
python -c "import fastapi; print('FastAPI OK')"
python -c "import uvicorn; print('Uvicorn OK')"
python main.py
```

**Test Frontend:**
```bash
npm --version
node --version
npm start
```

---

## 💡 Tips for Success

1. **Always run from project root** (KKT-Test folder)
2. **Don't close terminal windows** while app is running
3. **Wait for servers to fully start** before opening browser (30-60 seconds)
4. **Check both terminals** for error messages
5. **Restart servers** after changing .env files

---

## 🎯 Expected Behavior

When working correctly:

**Backend Terminal:**
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Frontend Terminal:**
```
Compiled successfully!

You can now view kawkawtrack-project in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.x.x:3000
```

**Browser:**
- Should see KawKaw Track interface
- No errors in console (F12)
- Can navigate between pages

---

## 📞 Still Stuck?

1. Read `QUICKSTART.md` for detailed setup
2. Check `SETUP_SUMMARY.md` for comprehensive guide
3. Review `API_SETUP.md` for API configuration
4. Make sure you have:
   - Node.js 14+
   - Python 3.8+
   - npm 6+
   - All dependencies installed

---

**Remember:** The `START-APP.bat` script does almost everything automatically. If you're having issues, just run that script first!

Good luck! 🚀