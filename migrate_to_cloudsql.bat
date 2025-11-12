@echo off
REM KawKawTrack Cloud SQL Migration Script for Windows
REM This script provides an easy way to run the migration process on Windows

setlocal enabledelayedexpansion

echo.
echo ========================================
echo   KawKawTrack Cloud SQL Migration
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher and try again
    pause
    exit /b 1
)

REM Check if required Python packages are installed
echo Checking required Python packages...
python -c "import sqlalchemy, psycopg2" >nul 2>&1
if errorlevel 1 (
    echo WARNING: Some required packages may be missing
    echo Installing required packages...
    pip install sqlalchemy psycopg2-binary google-cloud-sql-connector
    if errorlevel 1 (
        echo ERROR: Failed to install required packages
        pause
        exit /b 1
    )
)

REM Check if .env file exists
if not exist ".env" (
    echo WARNING: .env file not found
    echo Please ensure your database configuration is set up correctly
    echo.
)

REM Display menu
:menu
echo.
echo Please select an option:
echo 1. Run full migration (export, import, verify)
echo 2. Run migration without verification
echo 3. Export data only
echo 4. Import data only
echo 5. Verify migration only
echo 6. Rollback migration (drop tables)
echo 7. Rollback migration (truncate tables)
echo 8. Dry run migration (no changes)
echo 9. View migration logs
echo 0. Exit
echo.
set /p choice="Enter your choice (0-9): "

if "%choice%"=="1" goto full_migration
if "%choice%"=="2" goto migration_no_verify
if "%choice%"=="3" goto export_only
if "%choice%"=="4" goto import_only
if "%choice%"=="5" goto verify_only
if "%choice%"=="6" goto rollback_drop
if "%choice%"=="7" goto rollback_truncate
if "%choice%"=="8" goto dry_run
if "%choice%"=="9" goto view_logs
if "%choice%"=="0" goto exit

echo Invalid choice. Please try again.
goto menu

:full_migration
echo.
echo Starting full migration process...
echo This will export data from local PostgreSQL, import to Cloud SQL, and verify integrity.
echo.
set /p confirm="Are you sure you want to continue? (y/N): "
if /i not "%confirm%"=="y" goto menu

python scripts/migrate_to_cloudsql.py --auto-rollback
goto end

:migration_no_verify
echo.
echo Starting migration without verification...
echo This will export data from local PostgreSQL and import to Cloud SQL only.
echo.
set /p confirm="Are you sure you want to continue? (y/N): "
if /i not "%confirm%"=="y" goto menu

python scripts/migrate_to_cloudsql.py --skip-verification --auto-rollback
goto end

:export_only
echo.
echo Starting data export only...
echo This will export data from local PostgreSQL to CSV files.
echo.
python scripts/export_local_data.py
goto end

:import_only
echo.
echo Starting data import only...
echo This will import data from CSV files to Cloud SQL.
echo.
python scripts/import_to_cloudsql.py
goto end

:verify_only
echo.
echo Starting migration verification only...
echo This will verify data integrity between local and Cloud SQL databases.
echo.
python scripts/verify_migration.py
goto end

:rollback_drop
echo.
echo Starting rollback migration (DROP tables)...
echo This will permanently delete all migrated tables from Cloud SQL.
echo.
set /p confirm="Are you absolutely sure you want to continue? This cannot be undone! (type 'DELETE' to confirm): "
if not "!confirm!"=="DELETE" (
    echo Rollback cancelled.
    goto menu
)

python scripts/migrate_to_cloudsql.py --rollback-only --rollback-type drop
goto end

:rollback_truncate
echo.
echo Starting rollback migration (TRUNCATE tables)...
echo This will remove all data from migrated tables but keep the structure.
echo.
set /p confirm="Are you sure you want to continue? (y/N): "
if /i not "%confirm%"=="y" goto menu

python scripts/migrate_to_cloudsql.py --rollback-only --rollback-type truncate
goto end

:dry_run
echo.
echo Starting dry run migration...
echo This will simulate the migration without making any changes.
echo.
python scripts/migrate_to_cloudsql.py --dry-run
goto end

:view_logs
echo.
echo Available log files:
echo.
if exist "migration_logs\*.log" (
    dir /b migration_logs\*.log
    echo.
    set /p logfile="Enter log filename to view (or press Enter to skip): "
    if not "!logfile!"=="" (
        if exist "migration_logs\!logfile!" (
            echo.
            echo Displaying contents of !logfile!:
            echo ========================================
            type "migration_logs\!logfile!"
            echo ========================================
            echo.
        ) else (
            echo Log file not found: !logfile!
        )
    )
) else (
    echo No log files found in migration_logs directory.
)
pause
goto menu

:end
echo.
echo Operation completed. Check the output above for results.
echo.
pause
goto menu

:exit
echo.
echo Thank you for using KawKawTrack Cloud SQL Migration!
echo.
pause
exit /b 0