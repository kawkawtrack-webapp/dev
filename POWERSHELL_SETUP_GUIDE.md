# PowerShell Script Setup Guide for Google Cloud Services

This guide explains how to use the `enable-gcp-services.ps1` PowerShell script to enable all required Google Cloud services for the KKT web application deployment.

## Prerequisites

1. **Google Cloud SDK (gcloud)** must be installed
   - Download from: https://cloud.google.com/sdk/docs/install
   - Make sure it's added to your PATH

2. **Google Cloud Authentication**
   - Run: `gcloud auth login`
   - Run: `gcloud auth application-default login`

3. **PowerShell Execution Policy**
   - Windows may block PowerShell scripts by default
   - See "Execution Policy Setup" section below

## Execution Policy Setup

If you encounter execution policy errors when running the script, follow these steps:

### Option 1: Set Execution Policy for Current User (Recommended)

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Option 2: Set Execution Policy for Process (Temporary)

```powershell
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
```

### Option 3: Run Without Changing Policy (Bypass for Single Script)

```powershell
powershell -ExecutionPolicy Bypass -File .\enable-gcp-services.ps1
```

## Usage

### Basic Usage

```powershell
.\enable-gcp-services.ps1
```

This will enable all required services for the default project `gaia-capstone6-prd`.

### Verbose Mode

```powershell
.\enable-gcp-services.ps1 -Verbose
```

Shows detailed execution information including command outputs and debug information.

### Custom Project ID

```powershell
.\enable-gcp-services.ps1 -ProjectId "my-custom-project"
```

Enables services for a different Google Cloud project.

### Combined Options

```powershell
.\enable-gcp-services.ps1 -ProjectId "my-project" -Verbose
```

## What the Script Does

The script enables the following Google Cloud services:

1. **run.googleapis.com** - Cloud Run (for containerized application deployment)
2. **sql-component.googleapis.com** - Cloud SQL Component (database components)
3. **sqladmin.googleapis.com** - Cloud SQL Admin (database administration)
4. **artifactregistry.googleapis.com** - Artifact Registry (container image storage)
5. **cloudbuild.googleapis.com** - Cloud Build (CI/CD pipeline)
6. **vpcaccess.googleapis.com** - VPC Access (private connectivity)

## Script Features

- **Progress Indicators**: Shows progress bar during service enablement
- **Colored Output**: Uses colors to indicate success (green), warnings (yellow), errors (red), and info (cyan)
- **Retry Logic**: Automatically retries failed operations (3 attempts with 5-second delays)
- **Verification**: Verifies that all services are properly enabled
- **Error Handling**: Graceful handling of already-enabled services and other errors
- **Summary Report**: Shows detailed summary of enabled and failed services

## Troubleshooting

### "gcloud is not recognized" Error

1. Make sure Google Cloud SDK is installed
2. Restart PowerShell after installation
3. Check if gcloud is in your PATH: `Get-Command gcloud`

### Authentication Issues

1. Run: `gcloud auth login`
2. Follow the browser authentication process
3. Run: `gcloud auth application-default login`

### Permission Issues

1. Make sure you have the necessary IAM roles:
   - `Service Usage Admin` or `Editor`
   - `Project Owner` (recommended)

### Network Issues

1. Check your internet connection
2. Verify firewall settings allow access to Google Cloud APIs
3. Try running with verbose mode to see detailed error messages

## Example Output

```
=================================================
Google Cloud Services Enablement Script
=================================================

This script will enable all required services for KKT web application deployment
Target project: gaia-capstone6-prd

=================================================
Checking Prerequisites
=================================================

[2025-01-11 08:30:15] ✓ Google Cloud SDK is installed
[2025-01-11 08:30:16] ✓ Google Cloud authentication is active
[2025-01-11 08:30:17] ✓ Project 'gaia-capstone6-prd' is accessible
[2025-01-11 08:30:17] ✓ Project context set to 'gaia-capstone6-prd'

=================================================
Enabling Google Cloud Services
=================================================

[2025-01-11 08:30:18] ℹ Processing service 1/6: run.googleapis.com
[2025-01-11 08:30:18] ✓ run.googleapis.com is already enabled

[2025-01-11 08:30:19] ℹ Processing service 2/6: sql-component.googleapis.com
[2025-01-11 08:30:19] ℹ Enabling sql-component.googleapis.com...
[2025-01-11 08:30:45] ✓ sql-component.googleapis.com enabled successfully

... (continuing for all services) ...

=================================================
Summary Report
=================================================

[2025-01-11 08:32:10] ℹ Project: gaia-capstone6-prd
[2025-01-11 08:32:10] ℹ Total required services: 6
[2025-01-11 08:32:10] ℹ Successfully enabled: 6
[2025-01-11 08:32:10] ℹ Failed to enable: 0

Successfully Enabled Services:
  ✓ run.googleapis.com (already enabled)
  ✓ sql-component.googleapis.com
  ✓ sqladmin.googleapis.com
  ✓ artifactregistry.googleapis.com
  ✓ cloudbuild.googleapis.com
  ✓ vpcaccess.googleapis.com

🎉 All services are ready for KKT web application deployment!
```

## Next Steps

After running this script successfully:

1. Your Google Cloud project is ready for KKT web application deployment
2. You can proceed with the deployment process as outlined in the main documentation
3. If any services failed to enable, check the error messages and your permissions

## Additional Resources

- [Google Cloud SDK Documentation](https://cloud.google.com/sdk/docs)
- [Cloud Run Documentation](https://cloud.google.com/run/docs)
- [Cloud SQL Documentation](https://cloud.google.com/sql/docs)
- [PowerShell Execution Policy Documentation](https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies)