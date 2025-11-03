@echo off
echo ========================================
echo  KKT PostgreSQL Docker Setup
echo ========================================
echo.

echo Checking Docker status...
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Docker is not installed or not running!
    echo Please install Docker Desktop first.
    echo Download from: https://docs.docker.com/desktop/setup/install/windows-install/
    pause
    exit /b 1
)

echo Docker is available!
echo.

echo Starting PostgreSQL services...
echo This will start:
echo - PostgreSQL Database (port 5432)
echo - pgAdmin Web Interface (port 5050)
echo - Redis Cache (port 6379)
echo.

docker compose up -d postgres pgadmin redis

if %errorlevel% equ 0 (
    echo.
    echo ========================================
    echo  PostgreSQL Services Started Successfully!
    echo ========================================
    echo.
    echo Database Connection:
    echo   Host: localhost
    echo   Port: 5432
    echo   Database: kktweb_app
    echo   Username: kkt_user
    echo   Password: kkt_password123
    echo.
    echo pgAdmin Web Interface:
    echo   URL: http://localhost:5050
    echo   Email: admin@kkt.com
    echo   Password: admin123
    echo.
    echo Redis Cache:
    echo   Host: localhost
    echo   Port: 6379
    echo.
    echo To stop services: docker compose down
    echo To view logs: docker compose logs -f
    echo.
) else (
    echo.
    echo ERROR: Failed to start PostgreSQL services!
    echo Please check Docker Desktop is running and try again.
    echo.
)

pause