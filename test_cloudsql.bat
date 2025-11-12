@echo off
REM Cloud SQL Connectivity Test for Windows
REM This batch file makes it easy to run the Cloud SQL connectivity test

setlocal enabledelayedexpansion

echo.
echo ============================================================
echo Cloud SQL Connectivity Test for Windows
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://python.org
    echo.
    pause
    exit /b 1
)

REM Show Python version
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo Found Python version: !PYTHON_VERSION!
echo.

REM Check if the test script exists
if not exist "%~dp0test_cloudsql_simple.py" (
    echo ERROR: test_cloudsql_simple.py not found in the same directory
    echo Please ensure both files are in the same directory
    echo.
    pause
    exit /b 1
)

REM Check if we're in a virtual environment
if defined VIRTUAL_ENV (
    echo INFO: Running in virtual environment: !VIRTUAL_ENV!
) else (
    echo WARNING: Not in a virtual environment
    echo It's recommended to use a virtual environment for Python packages
    echo.
    set /p continue="Do you want to continue anyway? (Y/N): "
    if /i "!continue!"=="N" exit /b 0
    if /i "!continue!"=="n" exit /b 0
)

echo.
echo Installing required packages if needed...
echo.

REM Install required packages
pip install sqlalchemy psycopg2-binary python-dotenv >nul 2>&1
if errorlevel 1 (
    echo WARNING: Failed to install psycopg2-binary, trying pg8000 instead...
    pip install sqlalchemy pg8000 python-dotenv >nul 2>&1
    if errorlevel 1 (
        echo ERROR: Failed to install required packages
        echo Please run: pip install sqlalchemy psycopg2-binary python-dotenv
        echo.
        pause
        exit /b 1
    )
)

echo.
echo Running Cloud SQL connectivity test...
echo.

REM Run the test script
python "%~dp0test_cloudsql_simple.py"

REM Check the result
if errorlevel 1 (
    echo.
    echo ============================================================
    echo TEST FAILED
    echo ============================================================
    echo.
    echo The Cloud SQL connectivity test failed. Please check the error
    messages above and ensure your configuration is correct.
    echo.
) else (
    echo.
    echo ============================================================
    echo TEST COMPLETED SUCCESSFULLY
    echo ============================================================
    echo.
    echo The Cloud SQL connection is working properly!
    echo.
)

pause