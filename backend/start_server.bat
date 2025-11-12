@echo off
echo Starting KawKaw Track Backend Server...
echo.

REM Try to find Python in common locations
where python >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo Python not found in PATH. Trying common Python installations...
    
    REM Try Python 3.10
    if exist "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python310\python.exe" (
        set PYTHON_PATH=C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python310\python.exe
        goto :found_python
    )
    
    REM Try Python 3.9
    if exist "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python39\python.exe" (
        set PYTHON_PATH=C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python39\python.exe
        goto :found_python
    )
    
    REM Try Python 3.11
    if exist "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python311\python.exe" (
        set PYTHON_PATH=C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python311\python.exe
        goto :found_python
    )
    
    REM Try Python in default location
    if exist "C:\Python39\python.exe" (
        set PYTHON_PATH=C:\Python39\python.exe
        goto :found_python
    )
    
    echo ERROR: Python not found. Please install Python 3.9+ and add it to your PATH.
    echo You can download Python from: https://www.python.org/downloads/
    pause
    exit /b 1
) else (
    set PYTHON_PATH=python
    goto :found_python
)

:found_python
echo Found Python at: %PYTHON_PATH%
echo.

REM Check if required modules are installed
echo Checking required modules...
%PYTHON_PATH% -c "import uvicorn" 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Installing uvicorn...
    %PYTHON_PATH% -m pip install uvicorn
)

%PYTHON_PATH% -c "import fastapi" 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Installing fastapi...
    %PYTHON_PATH% -m pip install fastapi
)

%PYTHON_PATH% -c "import sqlalchemy" 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Installing sqlalchemy...
    %PYTHON_PATH% -m pip install sqlalchemy
)

echo.
echo Starting server...
%PYTHON_PATH% run_server.py %*

pause