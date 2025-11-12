@echo off
echo ========================================
echo   Starting Docker Desktop
echo ========================================

echo.
echo Step 1: Starting Docker Desktop...
echo This may take a few minutes...

REM Start Docker Desktop
start "" "C:\Program Files\Docker\Docker\Docker Desktop.exe"

echo.
echo Step 2: Waiting for Docker to start...
echo Please wait while Docker Desktop initializes...

:wait_loop
timeout /t 5 /nobreak >nul
docker version >nul 2>&1
if %errorlevel% neq 0 (
    echo   Still waiting for Docker...
    goto wait_loop
)

echo.
echo ✅ Docker Desktop is running!

echo.
echo Step 3: Testing Docker functionality...
docker ps >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Docker is working correctly!
    echo.
    echo You can now run: ./setup-postgresql.bat
) else (
    echo ❌ Docker is not responding properly.
    echo Please ensure Docker Desktop is fully started and try again.
    echo.
    echo If issues persist:
    echo 1. Close Docker Desktop completely
    echo 2. Restart as Administrator
    echo 3. Wait for it to fully load
    echo 4. Run this script again
)

echo.
pause