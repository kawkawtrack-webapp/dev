@echo off
setlocal enabledelayedexpansion

REM Cloud Run Deployment Prerequisites Verification Script for Windows
REM This script checks if all environment prerequisites are properly set up for Cloud Run deployment

title Cloud Run Prerequisites Verification

REM Color definitions (using ANSI escape codes for Windows 10+)
set "RED=[91m"
set "GREEN=[92m"
set "YELLOW=[93m"
set "BLUE=[94m"
set "PURPLE=[95m"
set "CYAN=[96m"
set "NC=[0m"

REM Global variables
set "VERBOSE=false"
set "FAILED_CHECKS=0"
set "TOTAL_CHECKS=0"
set "SUMMARY_REPORT="

REM Enable ANSI colors on Windows 10+
call :EnableANSI

REM Parse command line arguments
if "%1"=="-v" set "VERBOSE=true"
if "%1"=="--verbose" set "VERBOSE=true"
if "%1"=="-h" goto :usage
if "%1"=="--help" goto :usage

echo %CYAN%Cloud Run Deployment Prerequisites Verification%NC%
echo %CYAN%================================================%NC%

REM Run all checks
call :check_gcloud_sdk
call :check_gcloud_services
call :check_environment_variables
call :check_local_environment
call :check_network_connectivity

REM Display summary
call :display_summary
exit /b %ERRORLEVEL%

REM Function to enable ANSI colors on Windows 10+
:EnableANSI
for /f "tokens=4-5 delims=. " %%i in ('ver') do set VERSION=%%i.%%j
if "%version%" == "10.0" (
    reg add HKCU\Console /v VirtualTerminalLevel /t REG_DWORD /d 1 /f >nul 2>&1
)
goto :eof

REM Function to print status
:print_status
set "status=%~1"
set "message=%~2"
set "details=%~3"

set /a TOTAL_CHECKS+=1

if "%status%"=="PASS" (
    echo %GREEN%✓ PASS%NC%: %message%
    if "%VERBOSE%"=="true" if not "%details%"=="" echo    %CYAN%Details: %details%%NC%
    set "SUMMARY_REPORT=!SUMMARY_REPORT!✓ PASS: %message%^n"
) else if "%status%"=="FAIL" (
    echo %RED%✗ FAIL%NC%: %message%
    if not "%details%"=="" echo    %YELLOW%Suggestion: %details%%NC%
    set "SUMMARY_REPORT=!SUMMARY_REPORT!✗ FAIL: %message%^n"
    set /a FAILED_CHECKS+=1
) else if "%status%"=="WARN" (
    echo %YELLOW%⚠ WARN%NC%: %message%
    if not "%details%"=="" echo    %CYAN%Details: %details%%NC%
    set "SUMMARY_REPORT=!SUMMARY_REPORT!⚠ WARN: %message%^n"
) else if "%status%"=="INFO" (
    echo %BLUE%ℹ INFO%NC%: %message%
    if not "%details%"=="" echo    %CYAN%Details: %details%%NC%
)
goto :eof

REM Function to check if command exists
:command_exists
where %1 >nul 2>&1
goto :eof

REM Function to check Google Cloud SDK
:check_gcloud_sdk
echo.
echo %PURPLE%=== Google Cloud SDK Verification ===%NC%

REM Check if gcloud CLI is installed
call :command_exists gcloud
if %ERRORLEVEL%==0 (
    for /f "tokens=*" %%i in ('gcloud version --format^="value(bundled_python_version)" 2^>nul') do set GCLOUD_VERSION=%%i
    if "!GCLOUD_VERSION!"=="" (
        for /f "tokens=1" %%i in ('gcloud version 2^>nul ^| findstr /r "Google Cloud"') do set GCLOUD_VERSION=%%i
    )
    call :print_status "PASS" "gcloud CLI is installed" "Version: !GCLOUD_VERSION!"
) else (
    call :print_status "FAIL" "gcloud CLI is not installed" "Install Google Cloud SDK from https://cloud.google.com/sdk/docs/install"
    goto :eof
)

REM Check authentication status
for /f "tokens=*" %%i in ('gcloud auth list --filter^=status:ACTIVE --format^="value(account)" 2^>nul') do set ACTIVE_ACCOUNT=%%i
if not "!ACTIVE_ACCOUNT!"=="" (
    call :print_status "PASS" "gcloud is authenticated" "Active account: !ACTIVE_ACCOUNT!"
) else (
    call :print_status "FAIL" "gcloud is not authenticated" "Run 'gcloud auth login' to authenticate"
)

REM Check if project is configured
for /f "tokens=*" %%i in ('gcloud config get-value project 2^>nul') do set PROJECT_ID=%%i
if not "!PROJECT_ID!"=="" (
    call :print_status "PASS" "Google Cloud project is configured" "Project ID: !PROJECT_ID!"
) else (
    call :print_status "FAIL" "No Google Cloud project configured" "Run 'gcloud config set project YOUR_PROJECT_ID'"
)

REM Check required IAM permissions
if not "!PROJECT_ID!"=="" (
    gcloud projects get-iam-policy "!PROJECT_ID!" --format=json 2>nul | findstr /C:"roles/run.admin" /C:"roles/run.developer" /C:"roles/cloudbuild.builds.editor" /C:"roles/iam.serviceAccountUser" >nul
    if %ERRORLEVEL%==0 (
        call :print_status "PASS" "Required IAM permissions appear to be configured"
    ) else (
        call :print_status "WARN" "Some IAM permissions might be missing" "Ensure you have roles/run.admin, roles/run.developer, roles/cloudbuild.builds.editor"
    )
)
goto :eof

REM Function to check Google Cloud Services
:check_gcloud_services
echo.
echo %PURPLE%=== Google Cloud Services Verification ===%NC%

if "!PROJECT_ID!"=="" (
    call :print_status "FAIL" "Cannot check services - no project configured"
    goto :eof
)

REM Check required services
set "required_services=run.googleapis.com sql-component.googleapis.com sqladmin.googleapis.com artifactregistry.googleapis.com cloudbuild.googleapis.com"

for %%s in (%required_services%) do (
    gcloud services list --enabled --project="!PROJECT_ID!" --filter="config.name:%%s" --format="value(config.name)" 2>nul | findstr /C:"%%s" >nul
    if %ERRORLEVEL%==0 (
        call :print_status "PASS" "Service %%s is enabled"
    ) else (
        call :print_status "FAIL" "Service %%s is not enabled" "Run 'gcloud services enable %%s --project=!PROJECT_ID!'"
    )
)

REM Check Cloud SQL instance
gcloud sql instances list --project="!PROJECT_ID!" --format="value(name,state)" 2>nul | findstr /R "." >nul
if %ERRORLEVEL%==0 (
    for /f "tokens=1,2" %%i in ('gcloud sql instances list --project="!PROJECT_ID!" --format^="value(name,state)" 2^>nul ^| findstr /R "."') do (
        set SQL_NAME=%%i
        set SQL_STATE=%%j
    )
    if "!SQL_STATE!"=="RUNNABLE" (
        call :print_status "PASS" "Cloud SQL instance exists and is running" "Instance: !SQL_NAME!"
    ) else (
        call :print_status "FAIL" "Cloud SQL instance exists but is not running" "Instance: !SQL_NAME!, State: !SQL_STATE!"
    )
) else (
    call :print_status "FAIL" "No Cloud SQL instance found" "Create a Cloud SQL instance using 'gcloud sql instances create'"
)

REM Check Artifact Registry repository
gcloud artifacts repositories list --project="!PROJECT_ID!" --format="value(name)" 2>nul | findstr /R "." >nul
if %ERRORLEVEL%==0 (
    for /f "tokens=*" %%i in ('gcloud artifacts repositories list --project="!PROJECT_ID!" --format^="value(name)" 2^>nul ^| findstr /R "."') do set REPO_NAME=%%i
    call :print_status "PASS" "Artifact Registry repository exists" "Repository: !REPO_NAME!"
) else (
    call :print_status "FAIL" "No Artifact Registry repository found" "Create one using 'gcloud artifacts repositories create'"
)

REM Check VPC Access connector (optional)
gcloud compute networks vpc-access connectors list --project="!PROJECT_ID!" --format="value(name,state)" 2>nul | findstr /R "." >nul
if %ERRORLEVEL%==0 (
    for /f "tokens=1,2" %%i in ('gcloud compute networks vpc-access connectors list --project="!PROJECT_ID!" --format^="value(name,state)" 2^>nul ^| findstr /R "."') do (
        set CONNECTOR_NAME=%%i
        set CONNECTOR_STATE=%%j
    )
    if "!CONNECTOR_STATE!"=="READY" (
        call :print_status "PASS" "VPC Access connector exists and is ready"
    ) else (
        call :print_status "WARN" "VPC Access connector exists but not ready" "State: !CONNECTOR_STATE!"
    )
) else (
    call :print_status "WARN" "No VPC Access connector found" "Required for private Cloud SQL connections"
)
goto :eof

REM Function to check environment variables
:check_environment_variables
echo.
echo %PURPLE%=== Environment Variables Verification ===%NC%

REM Check if .env file exists
if exist ".env" (
    call :print_status "PASS" ".env file exists"
    
    REM Read environment variables from .env file
    for /f "usebackq tokens=1,2 delims==" %%a in (".env") do (
        set "%%a=%%b"
    )
    
    REM Check required variables
    set "required_vars=DATABASE_URL GOOGLE_CLIENT_ID GOOGLE_CLIENT_SECRET JWT_SECRET_KEY"
    
    for %%v in (%required_vars%) do (
        call set "var_value=%%!%%v!%%"
        if not "!var_value!"=="" (
            call :print_status "PASS" "Environment variable %%v is set"
        ) else (
            call :print_status "FAIL" "Environment variable %%v is not set" "Add %%v to your .env file"
        )
    )
    
    REM Validate database credentials format
    if not "!DATABASE_URL!"=="" (
        echo !DATABASE_URL! | findstr /R "^postgres://.+:.+@.+:.+/.+$" >nul
        if %ERRORLEVEL%==0 (
            call :print_status "PASS" "DATABASE_URL format is valid"
        ) else (
            call :print_status "FAIL" "DATABASE_URL format is invalid" "Expected format: postgres://user:password@host:port/database"
        )
    )
    
    REM Validate Google OAuth credentials
    if not "!GOOGLE_CLIENT_ID!"=="" if not "!GOOGLE_CLIENT_SECRET!"=="" (
        echo !GOOGLE_CLIENT_ID! | findstr /R "\.googleusercontent\.com$" >nul
        if %ERRORLEVEL%==0 (
            call :print_status "PASS" "Google OAuth Client ID format is valid"
        ) else (
            call :print_status "WARN" "Google OAuth Client ID format might be invalid" "Should end with .googleusercontent.com"
        )
        
        call set "secret_len=%%GOOGLE_CLIENT_SECRET%%"
        call set "secret_len=!secret_len!"
        if "!secret_len!" GTR 10 (
            call :print_status "PASS" "Google OAuth Client Secret appears valid"
        ) else (
            call :print_status "WARN" "Google OAuth Client Secret might be too short"
        )
    )
    
    REM Check JWT secret key
    if not "!JWT_SECRET_KEY!"=="" (
        call set "jwt_len=%%JWT_SECRET_KEY%%"
        call set "jwt_len=!jwt_len!"
        if "!jwt_len!" GEQ 32 (
            call :print_status "PASS" "JWT secret key length is sufficient"
        ) else (
            call :print_status "WARN" "JWT secret key should be at least 32 characters"
        )
    )
    
) else (
    call :print_status "FAIL" ".env file does not exist" "Create .env file from .env.example"
)
goto :eof

REM Function to check local environment
:check_local_environment
echo.
echo %PURPLE%=== Local Environment Verification ===%NC%

REM Check Docker
call :command_exists docker
if %ERRORLEVEL%==0 (
    docker info >nul 2>&1
    if %ERRORLEVEL%==0 (
        for /f "tokens=*" %%i in ('docker --version') do set DOCKER_VERSION=%%i
        call :print_status "PASS" "Docker is installed and running" "Version: !DOCKER_VERSION!"
    ) else (
        call :print_status "FAIL" "Docker is installed but not running" "Start Docker Desktop"
    )
) else (
    call :print_status "FAIL" "Docker is not installed" "Install Docker from https://docs.docker.com/get-docker/"
)

REM Check project structure
set "required_files=Dockerfile backend\main.py backend\requirements.txt package.json"

for %%f in (%required_files%) do (
    if exist "%%f" (
        call :print_status "PASS" "Required file exists: %%f"
    ) else (
        call :print_status "FAIL" "Required file missing: %%f" "Ensure project structure is complete"
    )
)

REM Check backend dependencies
if exist "backend\requirements.txt" (
    if exist "backend\venv" (
        call :print_status "PASS" "Python virtual environment exists"
    ) else if exist "backend\.venv" (
        call :print_status "PASS" "Python virtual environment exists"
    ) else if exist "venv" (
        call :print_status "PASS" "Python virtual environment exists"
    ) else (
        call :print_status "WARN" "No Python virtual environment found" "Create one with 'python -m venv backend\venv'"
    )
)

REM Check Node.js dependencies
if exist "package.json" (
    if exist "node_modules" (
        call :print_status "PASS" "Node.js dependencies are installed"
    ) else (
        call :print_status "WARN" "Node.js dependencies not installed" "Run 'npm install'"
    )
)
goto :eof

REM Function to check network connectivity
:check_network_connectivity
echo.
echo %PURPLE%=== Network Connectivity Verification ===%NC%

REM Check internet connection
ping -n 1 8.8.8.8 >nul 2>&1
if %ERRORLEVEL%==0 (
    call :print_status "PASS" "Internet connection is available"
) else (
    call :print_status "FAIL" "No internet connection" "Check your network connection"
)

REM Test Google Cloud API connectivity
curl -s --max-time 10 "https://www.googleapis.com/discovery/v1/apis" >nul 2>&1
if %ERRORLEVEL%==0 (
    call :print_status "PASS" "Google Cloud API connectivity is working"
) else (
    call :print_status "FAIL" "Cannot connect to Google Cloud APIs" "Check firewall and proxy settings"
)

REM Check Cloud SQL connectivity (if DATABASE_URL is set)
if not "!DATABASE_URL!"=="" (
    REM Extract host from DATABASE_URL (simplified approach)
    for /f "tokens=2 delims=@" %%i in ("!DATABASE_URL!") do set DB_HOST_PART=%%i
    for /f "tokens=1 delims=:" %%i in ("!DB_HOST_PART!") do set DB_HOST=%%i
    
    if not "!DB_HOST!"=="" (
        ping -n 1 "!DB_HOST!" >nul 2>&1
        if %ERRORLEVEL%==0 (
            call :print_status "PASS" "Can reach Cloud SQL host: !DB_HOST!"
        ) else (
            call :print_status "WARN" "Cannot ping Cloud SQL host: !DB_HOST!" "This might be normal if the instance is private"
        )
    )
)
goto :eof

REM Function to display summary
:display_summary
echo.
echo %PURPLE%=== Verification Summary ===%NC%
echo Total checks: %TOTAL_CHECKS%
echo Failed checks: %FAILED_CHECKS%
set /a PASSED_CHECKS=%TOTAL_CHECKS% - %FAILED_CHECKS%
echo Passed checks: %PASSED_CHECKS%

if %FAILED_CHECKS%==0 (
    echo.
    echo %GREEN%🎉 All prerequisites are met! You're ready for Cloud Run deployment.%NC%
    set "EXIT_CODE=0"
) else (
    echo.
    echo %RED%❌ %FAILED_CHECKS% check(s) failed. Please fix the issues before deploying.%NC%
    set "EXIT_CODE=1"
)

echo.
echo %CYAN%Detailed Report:%NC%
echo %SUMMARY_REPORT%

exit /b %EXIT_CODE%

REM Function to display usage
:usage
echo Usage: %0 [OPTIONS]
echo.
echo Options:
echo   -v, --verbose    Enable verbose output
echo   -h, --help       Display this help message
echo.
echo This script verifies all prerequisites for Cloud Run deployment including:
echo   - Google Cloud SDK setup and authentication
echo   - Required Google Cloud services
echo   - Environment variables configuration
echo   - Local environment setup
echo   - Network connectivity
exit /b 0