# 🚀 START HERE - KawKaw Track Setup

## ⚡ FASTEST WAY TO START (1 Minute)

### Windows Users:
1. **Double-click** `START-APP.bat`
2. Wait for 2 windows to open
3. Wait 30 seconds for servers to start
4. Open browser to: **http://localhost:3000**

**That's it! The script does everything automatically.**

---

## 📋 What the Script Does

✅ Creates `.env` files with your API keys  
✅ Installs missing dependencies  
✅ Starts backend server (port 8000)  
✅ Starts frontend server (port 3000)  

---

## 🔑 Your API Keys (Already Configured)

### Google Gemini (Primary AI)
```
Key: AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw
Model: gemini-pro
Status: ✅ Active
```

---

## 🆘 Having Issues?

### Issue: Script won't run
**Fix:** Right-click `START-APP.bat` → "Run as administrator"

### Issue: "Node.js not found"
**Fix:** 
1. Install Node.js: https://nodejs.org/
2. Restart terminal
3. Run `START-APP.bat` again

### Issue: "Python not found"
**Fix:**
1. Install Python: https://www.python.org/
2. ✅ Check "Add Python to PATH"
3. Restart terminal
4. Run `START-APP.bat` again

### Issue: Ports already in use
**Fix:**
```batch
# Kill process on port 3000
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Kill process on port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

---

## 📱 Manual Start (Alternative Method)

If you prefer to start manually:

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

## ✅ Verify Setup

Once running, check:

1. **Frontend:** http://localhost:3000 (should see app)
2. **Backend:** http://localhost:8000/docs (should see API docs)
3. **Browser Console:** Press F12, should see no errors

---

## 🎯 Test AI Features

1. Navigate to **AI Buddy** page
2. Type: "Hello, introduce yourself"
3. Should get AI response within 5 seconds

---

## 📚 Need More Help?

- **Quick Setup:** See `QUICKSTART.md`
- **Troubleshooting:** See `TROUBLESHOOTING.md`
- **Full Setup Guide:** See `SETUP_SUMMARY.md`
- **API Documentation:** See `API_SETUP.md`

---

## 🎉 You're Ready!

Your environment includes:
- ✅ Google Gemini AI
- ✅ Complete meal tracking
- ✅ Health coaching
- ✅ Emotion detection
- ✅ Recipe suggestions

**Just run `START-APP.bat` and start coding!**

---

**Version:** 1.0.0  
**Status:** ✅ Ready to Use  
**Support:** Check TROUBLESHOOTING.md for common issues