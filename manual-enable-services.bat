@echo off
setlocal enabledelayedexpansion

REM Manual Google Cloud Services Enablement Script for Windows
REM This script directly enables required GCP services for the KKT project

set PROJECT_ID=gaia-capstone6-prd
set REGION=us-central1
set REPO_NAME=kkt-repo

echo ========================================
echo Google Cloud Services Enablement Script
echo ========================================
echo.
echo Project ID: %PROJECT_ID%
echo Region: %REGION%
echo.

REM Function to enable a service
:enable_service
set service=%~1
echo [%TIME%] Enabling service: %service%

gcloud services enable %service% --project=%PROJECT_ID%
if !errorlevel! equ 0 (
    echo [SUCCESS] Successfully enabled: %service%
    set /a success_count+=1
) else (
    echo [ERROR] Failed to enable: %service%
    set /a failure_count+=1
    set failed_services=!failed_services! %service%
)
echo.
goto :eof

REM Function to create artifact registry repository
:create_artifact_repo
echo [%TIME%] Creating Artifact Registry repository: %REPO_NAME%

gcloud artifacts repositories create %REPO_NAME% --repository-format=docker --location=%REGION% --project=%PROJECT_ID%
if !errorlevel! equ 0 (
    echo [SUCCESS] Successfully created repository: %REPO_NAME%
    set /a success_count+=1
) else (
    echo [ERROR] Failed to create repository: %REPO_NAME%
    set /a failure_count+=1
    set failed_services=!failed_services! artifact-registry-repo
)
echo.
goto :eof

REM Function to verify service status
:verify_service
set service=%~1
gcloud services list --enabled --project=%PROJECT_ID% --filter="name:%service%" --format="value(name)" | findstr /C:"%service%" >nul
if !errorlevel! equ 0 (
    echo [VERIFIED] %service% is ENABLED
) else (
    echo [NOT ENABLED] %service% is NOT ENABLED
)
goto :eof

REM Initialize counters
set success_count=0
set failure_count=0
set failed_services=

echo === Enabling Services ===
echo.

REM Enable each service
call :enable_service run.googleapis.com
call :enable_service sql-component.googleapis.com
call :enable_service sqladmin.googleapis.com
call :enable_service artifactregistry.googleapis.com
call :enable_service cloudbuild.googleapis.com
call :enable_service vpcaccess.googleapis.com

echo === Creating Artifact Registry Repository ===
echo.

call :create_artifact_repo

echo === Verifying Service Status ===
echo.

call :verify_service run.googleapis.com
call :verify_service sql-component.googleapis.com
call :verify_service sqladmin.googleapis.com
call :verify_service artifactregistry.googleapis.com
call :verify_service cloudbuild.googleapis.com
call :verify_service vpcaccess.googleapis.com

echo.
echo === Verifying Artifact Registry Repository ===
gcloud artifacts repositories describe %REPO_NAME% --location=%REGION% --project=%PROJECT_ID% >nul 2>&1
if !errorlevel! equ 0 (
    echo [VERIFIED] Artifact Registry repository '%REPO_NAME%' exists
) else (
    echo [NOT FOUND] Artifact Registry repository '%REPO_NAME%' does not exist
)

echo.
echo ========================================
echo Summary
echo ========================================
echo.
echo Successful operations: %success_count%
echo Failed operations: %failure_count%

if %failure_count% equ 0 (
    echo.
    echo [SUCCESS] All services and repositories were successfully enabled/created!
) else (
    echo.
    echo [ERROR] The following services/repositories failed:
    echo !failed_services!
    echo.
    echo Troubleshooting suggestions:
    echo 1. Ensure you have the necessary permissions:
    echo    - Service Usage Admin
    echo    - Artifact Registry Admin
    echo    - Cloud Build Admin
    echo 2. Check if billing is enabled for the project
    echo 3. Verify your gcloud authentication: gcloud auth list
    echo 4. Set the correct project: gcloud config set project %PROJECT_ID%
)

echo.
echo Script completed at %date% %time%
echo.
pause