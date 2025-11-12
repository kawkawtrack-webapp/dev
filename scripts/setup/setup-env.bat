@echo off
setlocal enabledelayedexpansion

REM KawKaw Track - Environment Setup Script
REM This script creates .env files with the configured API keys

title KawKaw Track - Environment Configuration

echo ========================================
echo  KawKaw Track - Environment Setup
echo ========================================
echo.

REM Create root .env file
echo Creating root .env file...
(
echo # KawKaw Track - Environment Configuration
echo # Generated on %date% %time%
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
echo SECRET_KEY=kkt-dev-secret-key-%RANDOM%%RANDOM%
echo ACCESS_TOKEN_EXPIRE_MINUTES=30
echo.
echo # ================================
echo # AI SERVICES
echo # ================================

echo.
echo # Google Gemini Configuration
echo GEMINI_API_KEY=AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw
echo GEMINI_MODEL=gemini-pro
echo REACT_APP_GEMINI_API_KEY=AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw
echo.
echo # OpenAI Configuration ^(Optional/Fallback^)
echo OPENAI_API_KEY=
echo OPENAI_MODEL=gpt-3.5-turbo
echo OPENAI_MAX_TOKENS=1000
echo.
echo # AI Service Settings

echo AI_SERVICE_TIMEOUT=30
echo AI_RATE_LIMIT=100
echo AI_FALLBACK_ENABLED=true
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
echo ALLOWED_AUDIO_TYPES=mp3,wav,m4a,ogg
echo ALLOWED_VIDEO_TYPES=mp4,webm,mov,avi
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
echo FEATURE_NOTIFICATIONS=true
echo.
echo # ================================
echo # RATE LIMITING
echo # ================================
echo RATE_LIMIT_REQUESTS=100
echo RATE_LIMIT_WINDOW=3600
echo API_EMOTION_LIMIT=50
echo API_FOOD_LIMIT=100
echo API_AI_CHAT_LIMIT=30
echo.
echo # ================================
echo # DEMO MODE
echo # ================================
echo DEMO_MODE=false
echo DEMO_USER_ID=demo_user_123
echo.
echo # ================================
echo # LOGGING ^& MONITORING
echo # ================================
echo LOG_LEVEL=INFO
echo LOG_FILE=./logs/app.log
echo ENABLE_DEBUG_LOGS=true
echo DEBUG=true
echo.
echo # ================================
echo # DEVELOPMENT TOOLS
echo # ================================
echo REACT_APP_ENABLE_DEVTOOLS=true
echo ENABLE_API_DOCS=true
echo ENABLE_PERFORMANCE_MONITORING=true
) > .env

if exist .env (
    echo [SUCCESS] Root .env file created successfully!
) else (
    echo [ERROR] Failed to create root .env file
    pause
    exit /b 1
)

echo.
echo Creating backend .env file...

REM Create backend .env file
(
echo # KawKaw Track Backend - Environment Configuration
echo # Generated on %date% %time%
echo.
echo # ================================
echo # APPLICATION SETTINGS
echo # ================================
echo APP_NAME=KawKaw Track API
echo APP_VERSION=1.0.0
echo DEBUG=True
echo.
echo # ================================
echo # AUTHENTICATION ^& SECURITY
echo # ================================
echo SECRET_KEY=kkt-backend-secret-key-%RANDOM%%RANDOM%
echo ALGORITHM=HS256
echo ACCESS_TOKEN_EXPIRE_MINUTES=30
echo.
echo # ================================
echo # AI SERVICES
echo # ================================

echo.
echo # Google Gemini Configuration
echo # ----------------------------------------------------------------------
echo # Core API Keys (replace with your actual keys)
echo # ----------------------------------------------------------------------
echo GEMINI_API_KEY=
echo REACT_APP_GEMINI_API_KEY=

echo # Optional: OpenAI API Key (if you plan to use OpenAI models)
echo OPENAI_API_KEY=

echo # Optional: Database connection string (defaults to SQLite)
echo.
echo # AI Service Settings

echo AI_SERVICE_TIMEOUT=30
echo AI_RATE_LIMIT=100
echo.
echo # ================================
echo # DATABASE
echo # ================================
echo DATABASE_URL=sqlite:///./kawkaw_track.db
echo DB_ECHO=False
echo.
echo # ================================
echo # FILE UPLOADS
echo # ================================
echo UPLOAD_DIRECTORY=./uploads
echo MAX_UPLOAD_SIZE=10485760
echo.
echo # ================================
echo # CORS
echo # ================================
echo CORS_ORIGINS=http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000
echo.
echo # ================================
echo # LOGGING
echo # ================================
echo LOG_LEVEL=INFO
echo LOG_FILE=./logs/app.log
) > backend\.env

if exist backend\.env (
    echo [SUCCESS] Backend .env file created successfully!
) else (
    echo [ERROR] Failed to create backend .env file
    pause
    exit /b 1
)

echo.
echo ========================================
echo  Environment Setup Complete!
echo ========================================
echo.
echo The following files have been created:
echo   - .env ^(root directory^)
echo   - backend\.env ^(backend directory^)
echo.
echo API Keys Configured:

echo   [OK] Google Gemini API Key: AIzaSy...cSw

echo.
echo You can now start the application:
echo   1. Frontend: npm start
echo   2. Backend:  cd backend ^&^& python main.py
echo.
echo Press any key to exit...
pause >nul