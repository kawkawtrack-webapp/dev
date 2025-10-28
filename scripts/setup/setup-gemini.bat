@echo off
REM KawKaw Track - Gemini AI Setup Script
REM This script configures the application to use Google Gemini AI exclusively

echo ========================================
echo KawKaw Track - Gemini AI Setup
echo ========================================
echo.

REM Check if .env file exists
if exist .env (
    echo [WARNING] .env file already exists!
    echo Do you want to overwrite it? (Y/N)
    set /p OVERWRITE=
    if /i not "%OVERWRITE%"=="Y" (
        echo Setup cancelled.
        pause
        exit /b
    )
)

echo Creating .env file with Gemini configuration...
echo.

REM Create .env file
(
echo # KawKaw Track - Gemini AI Configuration
echo # Generated on %DATE% %TIME%
echo.
echo # ================================
echo # APPLICATION SETTINGS
echo # ================================
echo NODE_ENV=development
echo REACT_APP_NAME=KawKaw Track
echo REACT_APP_VERSION=1.0.0
echo.
echo # ================================
echo # API CONFIGURATION
echo # ================================
echo REACT_APP_API_URL=http://localhost:8000
echo REACT_APP_API_TIMEOUT=30000
echo.
echo # ================================
echo # AUTHENTICATION ^& SECURITY
echo # ================================
echo SECRET_KEY=your-super-secret-jwt-key-change-this-immediately
echo ACCESS_TOKEN_EXPIRE_MINUTES=30
echo.
echo # ================================
echo # AI SERVICES - GOOGLE GEMINI ONLY
echo # ================================
echo GEMINI_API_KEY=AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
echo GEMINI_MODEL=gemini-1.5-pro-latest
echo GEMINI_MAX_TOKENS=2000
echo GEMINI_TEMPERATURE=0.7
echo.
echo # React App Gemini Config
echo REACT_APP_GEMINI_API_KEY=AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
echo REACT_APP_GEMINI_MODEL=gemini-1.5-pro-latest
echo.
echo # AI Service Settings
echo AI_SERVICE_PROVIDER=gemini
echo AI_SERVICE_TIMEOUT=30
echo AI_RATE_LIMIT=100
echo.
echo # ================================
echo # DATABASE
echo # ================================
echo DATABASE_URL=sqlite:///./kawkaw_track.db
echo DB_ECHO=false
echo.
echo # ================================
echo # FILE UPLOADS
echo # ================================
echo UPLOAD_DIRECTORY=./uploads
echo MAX_UPLOAD_SIZE=10485760
echo ALLOWED_IMAGE_TYPES=jpg,jpeg,png,gif,webp
echo.
echo # ================================
echo # CORS ^& SECURITY
echo # ================================
echo CORS_ORIGINS=http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000
echo ALLOWED_HOSTS=localhost,127.0.0.1
echo.
echo # ================================
echo # FEATURE FLAGS
echo # ================================
echo FEATURE_EMOTION_DETECTION=true
echo FEATURE_FOOD_SCANNER=true
echo FEATURE_AI_COACHING=true
echo FEATURE_COMMUNITY=true
echo FEATURE_REWARDS=true
echo.
echo # ================================
echo # LOGGING
echo # ================================
echo LOG_LEVEL=INFO
echo DEBUG=true
) > .env

echo [SUCCESS] .env file created successfully!
echo.

REM Check if backend dependencies are installed
echo Checking backend dependencies...
if exist backend\venv (
    echo [INFO] Virtual environment found
    call backend\venv\Scripts\activate.bat
    pip list | findstr google-generativeai >nul
    if errorlevel 1 (
        echo [INFO] Installing backend dependencies...
        cd backend
        pip install -r requirements.txt
        cd ..
    ) else (
        echo [SUCCESS] Backend dependencies already installed
    )
) else (
    echo [WARNING] No virtual environment found in backend folder
    echo [INFO] Installing dependencies globally...
    cd backend
    pip install google-generativeai aiohttp
    cd ..
)
echo.

REM Check if frontend dependencies are installed
echo Checking frontend dependencies...
if exist node_modules (
    echo [SUCCESS] Node modules already installed
) else (
    echo [INFO] Installing frontend dependencies...
    call npm install
)
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Gemini API Configuration:
echo   API Key: AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
echo   Model: gemini-1.5-flash
echo   Provider: Google Gemini AI (Exclusive)
echo.
echo All OpenRouter and OpenAI references have been removed.
echo The application now uses Google Gemini AI exclusively.
echo.
echo Next Steps:
echo   1. Review the .env file and update SECRET_KEY
echo   2. Start backend: cd backend ^&^& python main.py
echo   3. Start frontend: npm start
echo   4. Test AI features in the application
echo.
echo For more information, see GEMINI_MIGRATION_COMPLETE.md
echo.
pause
