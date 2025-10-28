@echo off
setlocal enabledelayedexpansion

echo ========================================
echo  KawKaw Track - Setup Diagnostic
echo ========================================
echo.

REM Color codes
set "GREEN=[92m"
set "RED=[91m"
set "YELLOW=[93m"
set "BLUE=[94m"
set "NC=[0m"

echo Checking environment setup...
echo.

REM Check Node.js
where node >nul 2>&1
if %errorlevel% equ 0 (
    for /f "tokens=*" %%i in ('node --version') do set NODE_VERSION=%%i
    echo %GREEN%[OK]%NC% Node.js: !NODE_VERSION!
) else (
    echo %RED%[FAIL]%NC% Node.js not found
    set ERROR=1
)

REM Check npm
where npm >nul 2>&1
if %errorlevel% equ 0 (
    for /f "tokens=*" %%i in ('npm --version') do set NPM_VERSION=%%i
    echo %GREEN%[OK]%NC% npm: !NPM_VERSION!
) else (
    echo %RED%[FAIL]%NC% npm not found
    set ERROR=1
)

REM Check Python
where python >nul 2>&1
if %errorlevel% equ 0 (
    for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
    echo %GREEN%[OK]%NC% Python: !PYTHON_VERSION!
) else (
    echo %RED%[FAIL]%NC% Python not found
    set ERROR=1
)

echo.
echo Checking project files...
echo.

REM Check root .env
if exist ".env" (
    echo %GREEN%[OK]%NC% Root .env file exists

    findstr /C:"GEMINI_API_KEY" .env >nul 2>&1
    if %errorlevel% equ 0 (
        echo %GREEN%[OK]%NC% Gemini API key found in .env
    ) else (
        echo %YELLOW%[WARN]%NC% Gemini API key not found in .env
    )
) else (
    echo %RED%[FAIL]%NC% Root .env file missing
    set ERROR=1
)

REM Check backend .env
if exist "backend\.env" (
    echo %GREEN%[OK]%NC% Backend .env file exists

) else (
    echo %RED%[FAIL]%NC% Backend .env file missing
    set ERROR=1
)

REM Check node_modules
if exist "node_modules" (
    echo %GREEN%[OK]%NC% Frontend dependencies installed (node_modules exists)
) else (
    echo %RED%[FAIL]%NC% Frontend dependencies not installed
    echo %BLUE%       Run: npm install%NC%
    set ERROR=1
)

REM Check package.json
if exist "package.json" (
    echo %GREEN%[OK]%NC% package.json exists
) else (
    echo %RED%[FAIL]%NC% package.json missing
    set ERROR=1
)

REM Check backend files
if exist "backend\main.py" (
    echo %GREEN%[OK]%NC% backend/main.py exists
) else (
    echo %RED%[FAIL]%NC% backend/main.py missing
    set ERROR=1
)

if exist "backend\requirements.txt" (
    echo %GREEN%[OK]%NC% backend/requirements.txt exists
) else (
    echo %YELLOW%[WARN]%NC% backend/requirements.txt missing
)

echo.
echo Checking Python packages...
echo.

python -c "import fastapi" 2>nul
if %errorlevel% equ 0 (
    echo %GREEN%[OK]%NC% FastAPI installed
) else (
    echo %RED%[FAIL]%NC% FastAPI not installed
    echo %BLUE%       Run: cd backend ^&^& pip install -r requirements.txt%NC%
    set ERROR=1
)

python -c "import uvicorn" 2>nul
if %errorlevel% equ 0 (
    echo %GREEN%[OK]%NC% Uvicorn installed
) else (
    echo %RED%[FAIL]%NC% Uvicorn not installed
    set ERROR=1
)

echo.
echo Checking ports...
echo.

netstat -ano | findstr ":3000" >nul 2>&1
if %errorlevel% equ 0 (
    echo %YELLOW%[WARN]%NC% Port 3000 is in use (Frontend may be running)
) else (
    echo %GREEN%[OK]%NC% Port 3000 is available
)

netstat -ano | findstr ":8000" >nul 2>&1
if %errorlevel% equ 0 (
    echo %YELLOW%[WARN]%NC% Port 8000 is in use (Backend may be running)
) else (
    echo %GREEN%[OK]%NC% Port 8000 is available
)

echo.
echo ========================================
echo  Diagnostic Summary
echo ========================================
echo.

if defined ERROR (
    echo %RED%[FAIL]%NC% Setup has issues - see above
    echo.
    echo %YELLOW%Quick fixes:%NC%
    echo   1. Install missing dependencies: npm install
    echo   2. Install backend packages: cd backend ^&^& pip install -r requirements.txt
    echo   3. Make sure .env files exist with API keys
    echo.
    echo %BLUE%See QUICKSTART.md for detailed setup instructions%NC%
) else (
    echo %GREEN%[SUCCESS]%NC% All checks passed!
    echo.
    echo %BLUE%To start the application:%NC%
    echo.
    echo   Terminal 1: npm start
    echo   Terminal 2: cd backend ^&^& python main.py
    echo.
    echo %BLUE%Access the app at:%NC%
    echo   Frontend: http://localhost:3000
    echo   Backend:  http://localhost:8000/docs
)

echo.
pause
