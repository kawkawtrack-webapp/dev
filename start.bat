@echo off
setlocal enabledelayedexpansion

REM KawKaw Track - Windows Development Startup Script
REM This script sets up and starts both frontend and backend services

title KawKaw Track - Development Setup

REM Colors (limited in batch)
set "GREEN=[92m"
set "RED=[91m"
set "YELLOW=[93m"
set "BLUE=[94m"
set "PURPLE=[95m"
set "CYAN=[96m"
set "NC=[0m"

REM ASCII Art Logo
echo %CYAN%
echo  ╦╔═╔═╗╦ ╦╦╔═╔═╗╦ ╦  ╔╦╗╦═╗╔═╗╔═╗╦╔═
echo  ╠╩╗╠═╣║║║╠╩╗╠═╣║║║   ║ ╠╦╝╠═╣║  ╠╩╗
echo  ╩ ╩╩ ╩╚╩╝╩ ╩╩ ╩╚╩╝   ╩ ╩╚═╩ ╩╚═╝╩ ╩
echo %NC%

echo %BLUE%🚀 KawKaw Track Development Environment Setup%NC%
echo ==================================================

REM Function to check if command exists
where node >nul 2>&1
if %errorlevel% neq 0 (
    echo %RED%❌ Node.js is not installed. Please install Node.js 14+ first.%NC%
    pause
    exit /b 1
)

REM Check Node.js version
for /f "tokens=*" %%i in ('node --version') do set NODE_VERSION=%%i
echo %GREEN%✅ Node.js found: !NODE_VERSION!%NC%

REM Check npm
where npm >nul 2>&1
if %errorlevel% neq 0 (
    echo %RED%❌ npm is not installed. Please install npm first.%NC%
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('npm --version') do set NPM_VERSION=%%i
echo %GREEN%✅ npm found: !NPM_VERSION!%NC%

REM Check Python
where python >nul 2>&1
if %errorlevel% equ 0 (
    for /f "tokens=*" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
    echo %GREEN%✅ Python found: !PYTHON_VERSION!%NC%
    set PYTHON_CMD=python
) else (
    where python3 >nul 2>&1
    if %errorlevel% equ 0 (
        for /f "tokens=*" %%i in ('python3 --version 2^>^&1') do set PYTHON_VERSION=%%i
        echo %GREEN%✅ Python found: !PYTHON_VERSION!%NC%
        set PYTHON_CMD=python3
    ) else (
        echo %RED%❌ Python 3.8+ is not installed. Please install Python first.%NC%
        pause
        exit /b 1
    )
)

REM Check pip
where pip >nul 2>&1
if %errorlevel% equ 0 (
    for /f "tokens=*" %%i in ('pip --version 2^>^&1') do set PIP_VERSION=%%i
    echo %GREEN%✅ pip found: !PIP_VERSION!%NC%
    set PIP_CMD=pip
) else (
    where pip3 >nul 2>&1
    if %errorlevel% equ 0 (
        for /f "tokens=*" %%i in ('pip3 --version 2^>^&1') do set PIP_VERSION=%%i
        echo %GREEN%✅ pip found: !PIP_VERSION!%NC%
        set PIP_CMD=pip3
    ) else (
        echo %RED%❌ pip is not installed. Please install pip first.%NC%
        pause
        exit /b 1
    )
)

echo.

REM Environment setup
echo %BLUE%ℹ️  Setting up environment...%NC%

REM Create .env file if it doesn't exist
if not exist ".env" (
    if exist "env.example" (
        echo %BLUE%ℹ️  Creating .env file from template...%NC%
        copy env.example .env >nul
        echo %YELLOW%⚠️  Please edit .env file with your actual configuration values!%NC%
    ) else (
        echo %YELLOW%⚠️  .env file not found and no template available. Creating basic .env...%NC%
        (
            echo NODE_ENV=development
            echo REACT_APP_API_URL=http://localhost:8000
            echo SECRET_KEY=dev-secret-key-change-in-production
            echo DATABASE_URL=sqlite:///./kawkaw_track.db
            echo DEBUG=true
            echo CORS_ORIGINS=http://localhost:3000,http://localhost:5173
        ) > .env
    )
) else (
    echo %GREEN%✅ .env file already exists%NC%
)

REM Frontend setup
echo %PURPLE%📦 Setting up Frontend...%NC%

if not exist "node_modules" (
    echo %BLUE%ℹ️  Installing frontend dependencies...%NC%
    call npm install
    if !errorlevel! equ 0 (
        echo %GREEN%✅ Frontend dependencies installed successfully%NC%
    ) else (
        echo %RED%❌ Failed to install frontend dependencies%NC%
        pause
        exit /b 1
    )
) else (
    echo %GREEN%✅ Frontend dependencies already installed%NC%

    REM Check for outdated packages
    echo %BLUE%ℹ️  Checking for updates...%NC%
    call npm outdated 2>nul || echo No updates needed
)

REM Backend setup
echo %PURPLE%🐍 Setting up Backend...%NC%

cd backend

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo %BLUE%ℹ️  Creating Python virtual environment...%NC%
    %PYTHON_CMD% -m venv venv
    echo %GREEN%✅ Virtual environment created%NC%
)

REM Activate virtual environment
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
    echo %GREEN%✅ Virtual environment activated%NC%
) else (
    echo %RED%❌ Failed to activate virtual environment%NC%
    cd ..
    pause
    exit /b 1
)

REM Install Python dependencies
if exist "requirements.txt" (
    echo %BLUE%ℹ️  Installing Python dependencies...%NC%
    %PIP_CMD% install -r requirements.txt
    if !errorlevel! equ 0 (
        echo %GREEN%✅ Python dependencies installed successfully%NC%
    ) else (
        echo %RED%❌ Failed to install Python dependencies%NC%
        cd ..
        pause
        exit /b 1
    )
) else (
    echo %YELLOW%⚠️  requirements.txt not found%NC%
)

REM Initialize database
if exist "init_db.py" (
    echo %BLUE%ℹ️  Initializing database...%NC%
    %PYTHON_CMD% init_db.py
    echo %GREEN%✅ Database initialized%NC%
) else (
    echo %YELLOW%⚠️  Database initialization script not found%NC%
)

cd ..

REM Security check
echo %PURPLE%🔐 Running Security Checks...%NC%

echo %BLUE%ℹ️  Checking for npm vulnerabilities...%NC%
call npm audit --audit-level=moderate 2>nul || (
    echo %YELLOW%⚠️  Security vulnerabilities found. Run 'npm audit fix' to resolve them.%NC%
)

REM Create logs directory
if not exist "backend\logs" (
    mkdir backend\logs
    echo %GREEN%✅ Created logs directory%NC%
)

REM Create uploads directory
if not exist "backend\uploads" (
    mkdir backend\uploads
    echo %GREEN%✅ Created uploads directory%NC%
)

REM Final setup
echo.
echo %GREEN%🎉 Setup Complete!%NC%
echo ==================================

echo %BLUE%ℹ️  Your development environment is ready!%NC%
echo.
echo %CYAN%To start the application:%NC%
echo.
echo   %YELLOW%Frontend (React):%NC%
echo     %BLUE%npm start%NC%                    # Starts on http://localhost:3000
echo.
echo   %YELLOW%Backend (FastAPI):%NC%
echo     %BLUE%cd backend%NC%
echo     %BLUE%venv\Scripts\activate%NC%       # Activate virtual environment
echo     %BLUE%python main.py%NC%              # Starts on http://localhost:8000
echo.
echo   %YELLOW%Or use the convenience scripts:%NC%
echo     %BLUE%npm run dev%NC%                 # Start frontend
echo     %BLUE%start-backend.bat%NC%           # Start backend (if available)
echo.
echo %CYAN%Useful commands:%NC%
echo   %BLUE%npm run lint%NC%                # Check code quality
echo   %BLUE%npm run test%NC%                # Run tests
echo   %BLUE%npm run build%NC%               # Build for production
echo   %BLUE%npm run security:check%NC%      # Security audit
echo.
echo %CYAN%Documentation:%NC%
echo   %BLUE%Frontend:%NC% http://localhost:3000
echo   %BLUE%Backend API:%NC% http://localhost:8000/docs
echo   %BLUE%Project Docs:%NC% See docs/architecture/PROJECT_STRUCTURE.md
echo.

REM Check for additional setup requirements
findstr /C:"your-.*-key" .env >nul 2>&1 && (
    echo %YELLOW%⚠️  IMPORTANT: Update API keys in .env file%NC%
    echo    Edit .env and replace placeholder values with actual keys
    echo.
)

if not exist "backend\.env" (
    echo %BLUE%ℹ️  Consider creating a separate backend\.env file for backend-specific configuration%NC%
)

echo %GREEN%Happy coding! 🚀%NC%
echo.
echo Press any key to exit...
pause >nul
