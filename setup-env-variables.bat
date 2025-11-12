@echo off
REM setup-env-variables.bat
REM Script to manage environment variables for Cloud Run deployment (Windows version)
REM This script helps set up and validate all required environment variables

setlocal enabledelayedexpansion

REM Function to display header
:header
echo ========================================
echo %~1
echo ========================================
goto :eof

REM Function to display info
:info
echo [INFO] %~1
goto :eof

REM Function to display warning
:warning
echo [WARNING] %~1
goto :eof

REM Function to display error
:error
echo [ERROR] %~1
goto :eof

REM Function to show instructions
:show_instructions
call :header "Environment Variables Setup Instructions"

echo 1. Database Credentials (Cloud SQL)
echo    To set up database credentials:
echo    a. Go to Google Cloud Console ^> Cloud SQL ^> Instances
echo    b. Select your instance and go to 'Users' tab
echo    c. Create a new user or reset password for existing user
echo    d. Note the username and password for DB_USER and DB_PASS
echo    e. Your database name is typically 'postgres' unless you created a different one
echo.

echo 2. DB_SOCKET (Cloud SQL Unix Socket Path)
echo    Format: /cloudsql/PROJECT_ID:REGION:INSTANCE_NAME
echo    Example: /cloudsql/my-project-123:us-central1:my-instance
echo    Find this in your Cloud SQL instance details page
echo.

echo 3. JWT_SECRET_KEY
echo    Generate a secure random string:
echo    - PowerShell: [Convert]::ToBase64String((1..32^|%%{[byte](Get-Random)})[0..31])
echo.

echo 4. Google OAuth Credentials
echo    a. Go to Google Cloud Console ^> APIs ^& Services ^> Credentials
echo    b. Click 'Create Credentials' ^> 'OAuth client ID'
echo    c. Select 'Web application' as application type
echo    d. Add authorized redirect URIs (including your Cloud Run URL)
echo    e. Note the Client ID and Client Secret
echo.

echo 5. Using Secret Manager (Recommended for Production)
echo    Instead of environment variables, you can use Secret Manager:
echo    a. Create secrets: gcloud secrets create SECRET_NAME --replication-policy=automatic
echo    b. Add secret values: echo 'your-value' ^| gcloud secrets versions add SECRET_NAME --data-file=-
echo    c. Grant access: gcloud secrets add-iam-policy-binding SECRET_NAME --member='serviceAccount:YOUR_SERVICE_ACCOUNT' --role='roles/secretmanager.secretAccessor'
echo.
goto :eof

REM Function to create environment template
:create_env_template
call :header "Creating Environment File Template"

set env_file=.env.cloudrun

(
echo # Cloud Run Environment Variables Template
echo # Copy this file to .env and fill in your actual values
echo # DO NOT commit this file with real credentials to version control
echo.
echo # Database Configuration
echo DB_USER=your_database_username
echo DB_PASS=your_database_password
echo DB_NAME=postgres
echo DB_SOCKET=/cloudsql/PROJECT_ID:REGION:INSTANCE_NAME
echo.
echo # Authentication
echo JWT_SECRET_KEY=your_jwt_secret_key_here
echo.
echo # Google OAuth
echo GOOGLE_CLIENT_ID=your_google_client_id_here
echo GOOGLE_CLIENT_SECRET=your_google_client_secret_here
echo.
echo # Optional: Additional Configuration
echo CLOUD_RUN_URL=your_cloud_run_url_here
) > %env_file%

call :info "Environment template created: %env_file%"
call :warning "Remember to:"
echo   1. Copy this to .env and fill in actual values
echo   2. Add .env to your .gitignore file
echo   3. Never commit actual credentials to version control
echo.
goto :eof

REM Function to validate variables
:validate_variables
call :header "Validating Environment Variables"

set errors=0

REM Check DB_USER
if defined DB_USER (
    call :info "DB_USER is set"
) else (
    call :error "DB_USER is not set"
    set /a errors+=1
)

REM Check DB_PASS
if defined DB_PASS (
    call :info "DB_PASS is set"
) else (
    call :error "DB_PASS is not set"
    set /a errors+=1
)

REM Check DB_NAME
if defined DB_NAME (
    call :info "DB_NAME is set"
) else (
    call :error "DB_NAME is not set"
    set /a errors+=1
)

REM Check DB_SOCKET
if defined DB_SOCKET (
    call :info "DB_SOCKET is set"
) else (
    call :error "DB_SOCKET is not set"
    set /a errors+=1
)

REM Check JWT_SECRET_KEY
if defined JWT_SECRET_KEY (
    call :info "JWT_SECRET_KEY is set"
) else (
    call :error "JWT_SECRET_KEY is not set"
    set /a errors+=1
)

REM Check GOOGLE_CLIENT_ID
if defined GOOGLE_CLIENT_ID (
    call :info "GOOGLE_CLIENT_ID is set"
) else (
    call :error "GOOGLE_CLIENT_ID is not set"
    set /a errors+=1
)

REM Check GOOGLE_CLIENT_SECRET
if defined GOOGLE_CLIENT_SECRET (
    call :info "GOOGLE_CLIENT_SECRET is set"
) else (
    call :error "GOOGLE_CLIENT_SECRET is not set"
    set /a errors+=1
)

if %errors% equ 0 (
    call :info "All required environment variables are set!"
) else (
    call :error "%errors% required environment variables are missing"
)
goto :eof

REM Function to export variables
:export_variables
call :header "Exporting Environment Variables for Deployment"

if exist .env (
    call :info "Loading variables from .env file"
    REM In a real implementation, you would parse the .env file here
    call :warning "Note: Windows batch file cannot directly source .env files"
    call :warning "Please ensure variables are set in your environment"
) else (
    call :warning ".env file not found. Make sure variables are set in your environment."
)

call :validate_variables

set export_file=cloudrun-env-export.bat

(
echo @echo off
echo REM Exported environment variables for Cloud Run deployment
echo REM Generated on %date% %time%
echo.
echo set DB_USER=%DB_USER%
echo set DB_PASS=%DB_PASS%
echo set DB_NAME=%DB_NAME%
echo set DB_SOCKET=%DB_SOCKET%
echo set JWT_SECRET_KEY=%JWT_SECRET_KEY%
echo set GOOGLE_CLIENT_ID=%GOOGLE_CLIENT_ID%
echo set GOOGLE_CLIENT_SECRET=%GOOGLE_CLIENT_SECRET%
echo.
echo echo Environment variables exported successfully!
) > %export_file%

call :info "Export file created: %export_file%"
call :info "Run '%export_file%' to set variables in your current command prompt"
echo.
goto :eof

REM Function to show Secret Manager setup
:show_secret_manager_setup
call :header "Secret Manager Setup Instructions"

echo Creating Secrets with Secret Manager:
echo.

echo # Database Credentials
echo gcloud secrets create db-username --replication-policy=automatic
echo echo '%%DB_USER%%' ^| gcloud secrets versions add db-username --data-file=-
echo.
echo gcloud secrets create db-password --replication-policy=automatic
echo echo '%%DB_PASS%%' ^| gcloud secrets versions add db-password --data-file=-
echo.

echo # JWT Secret
echo gcloud secrets create jwt-secret --replication-policy=automatic
echo echo '%%JWT_SECRET_KEY%%' ^| gcloud secrets versions add jwt-secret --data-file=-
echo.

echo # Google OAuth Credentials
echo gcloud secrets create google-client-id --replication-policy=automatic
echo echo '%%GOOGLE_CLIENT_ID%%' ^| gcloud secrets versions add google-client-id --data-file=-
echo.
echo gcloud secrets create google-client-secret --replication-policy=automatic
echo echo '%%GOOGLE_CLIENT_SECRET%%' ^| gcloud secrets versions add google-client-secret --data-file=-
echo.

echo Granting Access to Service Account:
echo gcloud secrets add-iam-policy-binding db-username --member='serviceAccount:YOUR_SERVICE_ACCOUNT@PROJECT_ID.iam.gserviceaccount.com' --role='roles/secretmanager.secretAccessor'
echo gcloud secrets add-iam-policy-binding db-password --member='serviceAccount:YOUR_SERVICE_ACCOUNT@PROJECT_ID.iam.gserviceaccount.com' --role='roles/secretmanager.secretAccessor'
echo gcloud secrets add-iam-policy-binding jwt-secret --member='serviceAccount:YOUR_SERVICE_ACCOUNT@PROJECT_ID.iam.gserviceaccount.com' --role='roles/secretmanager.secretAccessor'
echo gcloud secrets add-iam-policy-binding google-client-id --member='serviceAccount:YOUR_SERVICE_ACCOUNT@PROJECT_ID.iam.gserviceaccount.com' --role='roles/secretmanager.secretAccessor'
echo gcloud secrets add-iam-policy-binding google-client-secret --member='serviceAccount:YOUR_SERVICE_ACCOUNT@PROJECT_ID.iam.gserviceaccount.com' --role='roles/secretmanager.secretAccessor'
echo.

echo Deploying with Secrets:
echo gcloud run deploy SERVICE_NAME --set-secrets=DB_USERNAME=db-username:latest,DB_PASSWORD=db-password:latest,JWT_SECRET=jwt-secret:latest,GOOGLE_CLIENT_ID=google-client-id:latest,GOOGLE_CLIENT_SECRET=google-client-secret:latest
echo.
goto :eof

REM Function to show help
:show_help
echo Usage: %~nx0 [OPTION]
echo.
echo Options:
echo   instructions    Show detailed setup instructions
echo   template        Create environment file template
echo   validate        Validate current environment variables
echo   export          Export variables for deployment
echo   secrets         Show Secret Manager setup instructions
echo   help            Show this help message
echo.
echo Examples:
echo   %~nx0 instructions  # Show setup instructions
echo   %~nx0 template      # Create .env template
echo   %~nx0 validate      # Check if all variables are set
echo   %~nx0 export        # Export variables for deployment
echo.
goto :eof

REM Main script logic
if "%1"=="instructions" goto show_instructions
if "%1"=="template" goto create_env_template
if "%1"=="validate" goto validate_variables
if "%1"=="export" goto export_variables
if "%1"=="secrets" goto show_secret_manager_setup
if "%1"=="help" goto show_help

REM Default to help if no valid option provided
goto show_help