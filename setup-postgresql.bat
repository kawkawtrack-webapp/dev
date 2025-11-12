@echo off
echo ========================================
echo  KKT PostgreSQL Integration Setup
echo ========================================
echo.

echo Step 1: Checking Docker installation...
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ ERROR: Docker is not installed!
    echo.
    echo Please install Docker Desktop first:
    echo 1. Go to: https://docs.docker.com/desktop/setup/install/windows-install/
    echo 2. Download Docker Desktop for Windows
    echo 3. Run the installer as administrator
    echo 4. Restart your computer
    echo 5. Start Docker Desktop
    echo 6. Run this script again
    echo.
    pause
    exit /b 1
)
echo ✅ Docker is installed!
echo.

echo Step 2: Starting PostgreSQL services...
echo This may take a few minutes on first run...
docker compose up -d postgres pgadmin redis

if %errorlevel% neq 0 (
    echo ❌ ERROR: Failed to start PostgreSQL services!
    echo Please ensure Docker Desktop is running and try again.
    pause
    exit /b 1
)
echo ✅ PostgreSQL services started!
echo.

echo Step 3: Waiting for PostgreSQL to be ready...
timeout /t 10 /nobreak >nul
echo.

echo Step 4: Installing Python dependencies...
cd backend
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ❌ ERROR: Failed to install Python dependencies!
    pause
    exit /b 1
)
echo ✅ Python dependencies installed!
echo.

echo Step 5: Initializing PostgreSQL database...
python scripts\init_postgres_db.py
if %errorlevel% neq 0 (
    echo ❌ ERROR: Failed to initialize database!
    pause
    exit /b 1
)
echo ✅ Database initialized!
echo.

cd ..

echo ========================================
echo  PostgreSQL Integration Complete!
echo ========================================
echo.
echo Your application is now configured to use PostgreSQL!
echo.
echo 🗄️  Database Connection:
echo    Host: localhost
echo    Port: 5432
echo    Database: kktweb_app
echo    Username: kkt_user
echo    Password: kkt_password123
echo.
echo 🌐 pgAdmin Web Interface:
echo    URL: http://localhost:5050
echo    Email: admin@kkt.com
echo    Password: admin123
echo.
echo 🔧 Management Commands:
echo    Start services: docker compose up -d
echo    Stop services: docker compose down
echo    View logs: docker compose logs -f postgres
echo    Restart: docker compose restart postgres
echo.
echo 🚀 Next Steps:
echo    1. Start your backend: cd backend ^&^& python run_server.py
echo    2. Start your frontend: npm run dev
echo    3. Open your application: http://localhost:5173
echo.
pause