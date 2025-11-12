@echo off
REM ----------------------------------------------------------------------
REM Cloud SQL Proxy Startup Script for Windows
REM ----------------------------------------------------------------------
REM This script starts the Cloud SQL Proxy for the KKT Web application
REM Instance: gaia-capstone6-prd:us-central1:kktweb-app
REM ----------------------------------------------------------------------

setlocal enabledelayedexpansion

echo ====================================================================
echo Cloud SQL Proxy Startup Script
echo ====================================================================
echo.

REM Configuration
set PROXY_EXE=cloud-sql-proxy.exe
set INSTANCE_CONNECTION=gaia-capstone6-prd:us-central1:kktweb-app
set PROXY_PORT=5433
set PROXY_DIR=%~dp0proxy

REM Check if proxy executable exists
if exist "%PROXY_DIR%\%PROXY_EXE%" (
    set PROXY_PATH=%PROXY_DIR%\%PROXY_EXE%
    echo Found proxy at: !PROXY_PATH!
) else if exist "%~dp0%PROXY_EXE%" (
    set PROXY_PATH=%~dp0%PROXY_EXE%
    echo Found proxy at: !PROXY_PATH!
) else (
    echo ERROR: Cloud SQL Proxy executable not found!
    echo.
    echo Please download the Cloud SQL Proxy from:
    echo https://github.com/GoogleCloudPlatform/cloud-sql-proxy/releases
    echo.
    echo Save it as cloud-sql-proxy.exe in one of these locations:
    echo   1. In the 'proxy' subdirectory of this project
    echo   2. In the root directory of this project
    echo.
    pause
    exit /b 1
)

echo.
echo Starting Cloud SQL Proxy with the following settings:
echo   Instance: %INSTANCE_CONNECTION%
echo   Local Port: %PROXY_PORT%
echo   Executable: !PROXY_PATH!
echo.

REM Check if proxy is already running
echo Checking if Cloud SQL Proxy is already running...
tasklist /FI "IMAGENAME eq cloud-sql-proxy.exe" 2>NUL | find /I /N "cloud-sql-proxy.exe">NUL
if %ERRORLEVEL% equ 0 (
    echo WARNING: Cloud SQL Proxy is already running!
    echo.
    echo Please stop the existing proxy first, or press Ctrl+C to cancel.
    echo.
    pause
)

REM Start the proxy
echo.
echo ====================================================================
echo Starting Cloud SQL Proxy...
echo ====================================================================
echo.
echo The proxy will start in a new window.
echo Keep this window open while you need the database connection.
echo.
echo Press Ctrl+C in the proxy window to stop the proxy.
echo.

REM Start proxy in a new window with proper configuration
start "Cloud SQL Proxy" cmd /k "echo Cloud SQL Proxy Running... && echo Instance: %INSTANCE_CONNECTION% && echo Local Port: %PROXY_PORT% && echo. && echo Press Ctrl+C to stop the proxy && echo. && !PROXY_PATH! -instances=%INSTANCE_CONNECTION%=tcp:%PROXY_PORT% -verbose"

echo.
echo Cloud SQL Proxy started in a new window.
echo.
echo You can now:
echo 1. Test the connection with: python test_proxy_connection.py
echo 2. Start your application with: npm run dev
echo.
echo To stop the proxy, close the proxy window or press Ctrl+C in it.
echo.

REM Optional: Wait a moment and test connection
set /p TEST_CONNECTION="Would you like to test the connection now? (y/n): "
if /i "%TEST_CONNECTION%"=="y" (
    echo.
    echo Waiting 3 seconds for proxy to start...
    timeout /t 3 /nobreak >nul
    
    echo Testing connection...
    python test_proxy_connection.py
)

echo.
echo Done! The proxy will continue running until you stop it.
pause