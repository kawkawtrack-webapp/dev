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

echo [OK] Node.js and Python are installed
echo.

REM Check if react-scripts is installed
if not exist "node_modules\react-scripts" (
    echo [INFO] Installing dependencies (this may take a few minutes)...
    call npm install
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install dependencies
        pause
        exit /b 1
    )
    echo [OK] Dependencies installed
)

echo.
echo ========================================
echo  Starting Servers
echo ========================================
echo.
echo [INFO] Backend will start on: http://localhost:8000
echo [INFO] Frontend will start on: http://localhost:3000
echo [INFO] API Documentation: http://localhost:8000/docs
echo.
echo Opening 2 command windows...
echo - Backend Server (Python/FastAPI)
echo - Frontend Server (React)
echo.
echo DO NOT CLOSE these windows while using the app!
echo Press Ctrl+C in each window to stop the servers.
echo.

REM Start backend in new window
start "KawKaw Track - Backend Server" cmd /k "cd backend && echo Starting Backend Server on port 8000... && echo. && python main.py"

REM Wait 3 seconds for backend to start
echo [INFO] Waiting for backend to start...
timeout /t 3 /nobreak >nul

REM Start frontend in new window
start "KawKaw Track - Frontend Server" cmd /k "echo Starting Frontend Server on port 3000... && echo This will take 30-60 seconds... && echo. && npm start"

echo.
echo ========================================
echo  Servers Starting...
echo ========================================
echo.
echo [OK] Both servers are starting!
echo.
echo Wait about 30-60 seconds, then open your browser to:
echo.
echo     http://localhost:3000
echo.
echo You can close this window now.
echo The app will continue running in the other 2 windows.
echo.
echo To stop the app: Press Ctrl+C in each server window
echo.
pause
