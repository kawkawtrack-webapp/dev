@echo off
REM Google Cloud Services Enablement Script for KKT Web Application (Windows)
REM This script enables all required GCP services for the KKT web application deployment

setlocal enabledelayedexpansion

REM Configuration
set PROJECT_ID=gaia-capstone6-prd
set REQUIRED_SERVICES=run.googleapis.com sql-component.googleapis.com sqladmin.googleapis.com artifactregistry.googleapis.com cloudbuild.googleapis.com vpcaccess.googleapis.com
set RETRY_COUNT=3
set RETRY_DELAY=5

REM Initialize counters
set /a total_services=0
set /a enabled_count=0
set /a failed_count=0

REM Parse command line arguments
set VERBOSE=false
:parse_args
if "%1"=="-v" set VERBOSE=true
if "%1"=="--verbose" set VERBOSE=true
if "%1"=="-h" goto :usage
if "%1"=="--help" goto :usage
shift
if not "%1"=="" goto :parse_args

REM Main execution
call :header "Google Cloud Services Enablement Script"
echo This script will enable all required services for KKT web application deployment
echo Target project: %PROJECT_ID%
echo.

call :check_prerequisites
if errorlevel 1 exit /b 1

call :enable_services
if errorlevel 1 exit /b 1

call :verify_services
if errorlevel 1 exit /b 1

call :display_summary

REM Exit with appropriate code
if %failed_count% equ 0 (
    exit /b 0
) else (
    exit /b 1
)

REM Function to display header
:header
echo.
echo ==================================================
echo %~1
echo ==================================================
echo.
goto :eof

REM Function to print colored output (Windows 10+ supports ANSI escape codes)
:print_success
echo [92m[!date! !time!] ✓ %~1[0m
goto :eof

:print_warning
echo [93m[!date! !time!] ⚠ %~1[0m
goto :eof

:print_error
echo [91m[!date! !time!] ✗ %~1[0m
goto :eof

:print_info
echo [94m[!date! !time!] ℹ %~1[0m
goto :eof

REM Function to display usage
:usage
echo Usage: %0 [OPTIONS]
echo.
echo Options:
echo   -v, --verbose    Enable verbose output
echo   -h, --help       Display this help message
echo.
echo This script enables the following Google Cloud services for project '%PROJECT_ID%':
for %%s in (%REQUIRED_SERVICES%) do echo   - %%s
echo.
exit /b 0

REM Function to check prerequisites
:check_prerequisites
call :header "Checking Prerequisites"

REM Check if gcloud is installed
gcloud version >nul 2>&1
if errorlevel 1 (
    call :print_error "Google Cloud SDK (gcloud) is not installed or not in PATH"
    call :print_info "Please install it from: https://cloud.google.com/sdk/docs/install"
    exit /b 1
)
call :print_success "Google Cloud SDK is installed"

REM Check if user is authenticated
gcloud auth list --filter=status:ACTIVE --format="value(account)" 2>nul | findstr /r "." >nul
if errorlevel 1 (
    call :print_error "No active Google Cloud authentication found"
    call :print_info "Please run: gcloud auth login"
    exit /b 1
)
call :print_success "Google Cloud authentication is active"

REM Check if project exists and is accessible
gcloud projects describe "%PROJECT_ID%" >nul 2>&1
if errorlevel 1 (
    call :print_error "Project '%PROJECT_ID%' not found or not accessible"
    call :print_info "Please check the project ID and your permissions"
    exit /b 1
)
call :print_success "Project '%PROJECT_ID%' is accessible"

REM Set the current project
gcloud config set project "%PROJECT_ID%" >nul 2>&1
call :print_success "Project context set to '%PROJECT_ID%'"

goto :eof

REM Function to check if a service is already enabled
:is_service_enabled
set service=%1
gcloud services list --enabled --project="%PROJECT_ID%" --filter="name:%service%" --format="value(name)" 2>nul | findstr /c:"%service%" >nul
goto :eof

REM Function to enable a single service with retry logic
:enable_service
set service=%1
set attempt=1

:enable_retry
if "%VERBOSE%"=="true" (
    call :print_info "Attempt !attempt!/%RETRY_COUNT% to enable %service%"
)

gcloud services enable "%service%" --project="%PROJECT_ID%" >nul 2>&1
if errorlevel 1 (
    if !attempt! geq %RETRY_COUNT% (
        exit /b 1
    ) else (
        call :print_warning "Failed to enable %service% (attempt !attempt!/%RETRY_COUNT%). Retrying in %RETRY_DELAY% seconds..."
        timeout /t %RETRY_DELAY% /nobreak >nul
        set /a attempt+=1
        goto :enable_retry
    )
)
exit /b 0

REM Function to enable all required services
:enable_services
call :header "Enabling Google Cloud Services"

REM Count total services
for %%s in (%REQUIRED_SERVICES%) do set /a total_services+=1

set /a current_service=0
for %%s in (%REQUIRED_SERVICES%) do (
    set /a current_service+=1
    set service=%%s
    call :print_info "Processing service !current_service!/%total_services%: !service!"
    
    call :is_service_enabled "!service!"
    if errorlevel 1 (
        call :print_info "Enabling !service!..."
        call :enable_service "!service!"
        if errorlevel 1 (
            call :print_error "Failed to enable !service! after %RETRY_COUNT% attempts"
            set /a failed_count+=1
            set failed_services[!failed_count!]=!service!
        ) else (
            call :print_success "!service! enabled successfully"
            set /a enabled_count+=1
            set enabled_services[!enabled_count!]=!service!
        )
    ) else (
        call :print_success "!service! is already enabled"
        set /a enabled_count+=1
        set enabled_services[!enabled_count!]=!service! (already enabled)
    )
    echo.
)

goto :eof

REM Function to verify services are enabled
:verify_services
call :header "Verifying Service Enablement"

set verification_passed=true

for %%s in (%REQUIRED_SERVICES%) do (
    set service=%%s
    call :is_service_enabled "!service!"
    if errorlevel 1 (
        call :print_error "!service! is NOT enabled"
        set verification_passed=false
    ) else (
        call :print_success "!service! is enabled"
    )
)

if "%verification_passed%"=="true" (
    call :print_success "All required services are enabled!"
    exit /b 0
) else (
    call :print_error "Some services are not enabled. Please check the failed services above."
    exit /b 1
)

goto :eof

REM Function to display summary report
:display_summary
call :header "Summary Report"

call :print_info "Project: %PROJECT_ID%"
call :print_info "Total required services: %total_services%"
call :print_info "Successfully enabled: %enabled_count%"
call :print_info "Failed to enable: %failed_count%"
echo.

if %enabled_count% gtr 0 (
    echo [92mSuccessfully Enabled Services:[0m
    for /l %%i in (1,1,%enabled_count%) do (
        echo   ✓ !enabled_services[%%i]!
    )
    echo.
)

if %failed_count% gtr 0 (
    echo [91mFailed Services:[0m
    for /l %%i in (1,1,%failed_count%) do (
        echo   ✗ !failed_services[%%i]!
    )
    echo.
    call :print_warning "Please manually enable the failed services or check your permissions"
)

if %failed_count% equ 0 (
    echo [92m🎉 All services are ready for KKT web application deployment![0m
) else (
    echo [93m⚠️  Some services need attention before proceeding with deployment[0m
)

goto :eof