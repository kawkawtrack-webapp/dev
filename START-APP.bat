@echo off
title KawKaw Track - Application Launcher
color 0A

echo ========================================
echo  KawKaw Track - Starting Application
echo ========================================
echo.

REM Check if Node.js is installed
where node >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Node.js is not installed!
    echo Please install Node.js from https://nodejs.org/
    pause
    exit /b 1
)

REM Check if Python is installed
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed!
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

REM Check if .env files exist
if not exist ".env" (
    echo [ERROR] Root .env file not found!
    echo.
    echo Creating .env file with your API keys...
    (
        echo # KawKaw Track Configuration
        echo NODE_ENV=development
        echo REACT_APP_API_URL=http://localhost:8000
        echo.
        echo # Google Gemini API
        echo GEMINI_API_KEY=AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw
        echo REACT_APP_GEMINI_API_KEY=AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw
        echo.
        echo # Settings
        echo AI_SERVICE_PROVIDER=gemini
        echo DATABASE_URL=sqlite:///./kawkaw_track.db
        echo CORS_ORIGINS=http://localhost:3000,http://localhost:5173
        echo DEBUG=true
    ) > .env
    echo [OK] Created .env file
)

if not exist "backend\.env" (
    echo [ERROR] Backend .env file not found!
    echo.
    echo Creating backend/.env file...
    (
        echo # KawKaw Track Backend Configuration
        echo DEBUG=True
        echo.
        echo # Google Gemini API
        echo GEMINI_API_KEY=AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw
        echo.
        echo # Settings
        echo AI_SERVICE_PROVIDER=gemini
        echo DATABASE_URL=sqlite:///./kawkaw_track.db
        echo CORS_ORIGINS=http://localhost:3000,http://localhost:5173
    ) > backend\.env
    echo [OK] Created backend/.env file
)

REM Check if node_modules exists
if not exist "node_modules" (
    echo.
    echo [INFO] Installing frontend dependencies...
    echo This may take a few minutes...
    call npm install
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install frontend dependencies
        pause
        exit /b 1
    )
    echo [OK] Frontend dependencies installed
)

REM Check if backend dependencies are installed
echo.
echo [INFO] Checking backend dependencies...
python -c "import fastapi" 2>nul
if %errorlevel% neq 0 (
    echo [INFO] Installing backend dependencies...
    cd backend
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install backend dependencies
        cd ..
        pause
        exit /b 1
    )
    cd ..
    echo [OK] Backend dependencies installed
)

echo.
echo ========================================
echo  Starting KawKaw Track
echo ========================================
echo.
echo [1] Frontend will start on: http://localhost:3000
echo [2] Backend will start on:  http://localhost:8000
echo [3] API Docs available at:  http://localhost:8000/docs
echo.
echo Opening 2 command windows...
echo - Do NOT close them while using the app
echo - Press Ctrl+C in each window to stop
echo.

REM Start backend in new window
start "KawKaw Track - Backend" cmd /k "cd backend && echo Starting Backend Server... && python main.py"

REM Wait a moment for backend to start
timeout /t 3 /nobreak >nul

REM Start frontend in new window
start "KawKaw Track - Frontend" cmd /k "echo Starting Frontend Server... && npm start"

echo.
echo [OK] Application is starting...
echo.
echo Wait for both servers to start (about 30 seconds)
echo Then open your browser to: http://localhost:3000
echo.
echo This window can be closed once the app is running.
echo.
pause
