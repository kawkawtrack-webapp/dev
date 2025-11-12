# KawKaw Track Backend Server Startup Script
# This script helps find and use the correct Python installation

Write-Host "Starting KawKaw Track Backend Server..." -ForegroundColor Cyan
Write-Host ""

# Function to test if a Python installation works
function Test-PythonInstallation {
    param (
        [string]$PythonPath
    )
    
    try {
        $result = & $PythonPath --version 2>&1
        if ($LASTEXITCODE -eq 0) {
            return $true
        }
        return $false
    } catch {
        return $false
    }
}

# Function to install required packages
function Install-RequiredPackages {
    param (
        [string]$PythonPath
    )
    
    Write-Host "Checking required modules..." -ForegroundColor Yellow
    
    # Check and install uvicorn
    try {
        & $PythonPath -c "import uvicorn" 2>$null
        if ($LASTEXITCODE -ne 0) {
            Write-Host "Installing uvicorn..." -ForegroundColor Yellow
            & $PythonPath -m pip install uvicorn
        }
    } catch {
        Write-Host "Installing uvicorn..." -ForegroundColor Yellow
        & $PythonPath -m pip install uvicorn
    }
    
    # Check and install fastapi
    try {
        & $PythonPath -c "import fastapi" 2>$null
        if ($LASTEXITCODE -ne 0) {
            Write-Host "Installing fastapi..." -ForegroundColor Yellow
            & $PythonPath -m pip install fastapi
        }
    } catch {
        Write-Host "Installing fastapi..." -ForegroundColor Yellow
        & $PythonPath -m pip install fastapi
    }
    
    # Check and install sqlalchemy
    try {
        & $PythonPath -c "import sqlalchemy" 2>$null
        if ($LASTEXITCODE -ne 0) {
            Write-Host "Installing sqlalchemy..." -ForegroundColor Yellow
            & $PythonPath -m pip install sqlalchemy
        }
    } catch {
        Write-Host "Installing sqlalchemy..." -ForegroundColor Yellow
        & $PythonPath -m pip install sqlalchemy
    }
    
    Write-Host "Required modules checked." -ForegroundColor Green
}

# Try to find Python in common locations
$pythonPaths = @(
    "python",  # Try system PATH first
    "C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python310\python.exe",
    "C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python39\python.exe",
    "C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python311\python.exe",
    "C:\Python39\python.exe",
    "C:\Python310\python.exe",
    "C:\Python311\python.exe"
)

$foundPython = $null

foreach ($path in $pythonPaths) {
    if (Test-Path $path) {
        if (Test-PythonInstallation -PythonPath $path) {
            $foundPython = $path
            Write-Host "Found working Python at: $path" -ForegroundColor Green
            break
        }
    }
}

if (-not $foundPython) {
    Write-Host "ERROR: Python not found or not working properly." -ForegroundColor Red
    Write-Host "Please install Python 3.9+ and add it to your PATH." -ForegroundColor Red
    Write-Host "You can download Python from: https://www.python.org/downloads/" -ForegroundColor Cyan
    Read-Host "Press Enter to exit"
    exit 1
}

# Install required packages
Install-RequiredPackages -PythonPath $foundPython

Write-Host ""
Write-Host "Starting server..." -ForegroundColor Green
Write-Host "Using Python: $foundPython" -ForegroundColor Gray

# Run the server
try {
    & $foundPython run_server.py $args
} catch {
    Write-Host "Error starting server: $_" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}