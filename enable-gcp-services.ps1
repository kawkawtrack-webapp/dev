<#
.SYNOPSIS
    Enables all required Google Cloud services for KKT web application deployment.

.DESCRIPTION
    This PowerShell script enables all required Google Cloud Platform services for the KKT web application deployment.
    It includes progress indicators, error handling, retry logic, and verification of service enablement.

.PARAMETER Verbose
    Enables verbose output to show detailed execution information.

.PARAMETER ProjectId
    The Google Cloud project ID. Defaults to "gaia-capstone6-prd".

.EXAMPLE
    .\enable-gcp-services.ps1
    
    Enables all required services for the default project.

.EXAMPLE
    .\enable-gcp-services.ps1 -Verbose
    
    Enables all required services with verbose output.

.EXAMPLE
    .\enable-gcp-services.ps1 -ProjectId "my-custom-project"
    
    Enables all required services for a custom project.

.NOTES
    File Name      : enable-gcp-services.ps1
    Prerequisite   : Google Cloud SDK (gcloud) must be installed and authenticated
    Execution Policy: May need to run: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory=$false)]
    [string]$ProjectId = "gaia-capstone6-prd"
)

# Script configuration
$script:RequiredServices = @(
    "run.googleapis.com",
    "sql-component.googleapis.com", 
    "sqladmin.googleapis.com",
    "artifactregistry.googleapis.com",
    "cloudbuild.googleapis.com",
    "vpcaccess.googleapis.com"
)
$script:RetryCount = 3
$script:RetryDelay = 5
$script:EnabledServices = @()
$script:FailedServices = @()

# Helper functions for colored output
function Write-Success {
    param([string]$Message)
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Write-Host "[$timestamp] [SUCCESS] $Message" -ForegroundColor Green
}

function Write-Warning {
    param([string]$Message)
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Write-Host "[$timestamp] [WARNING] $Message" -ForegroundColor Yellow
}

function Write-Error {
    param([string]$Message)
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Write-Host "[$timestamp] [ERROR] $Message" -ForegroundColor Red
}

function Write-Info {
    param([string]$Message)
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Write-Host "[$timestamp] [INFO] $Message" -ForegroundColor Cyan
}

function Write-Header {
    param([string]$Title)
    Write-Host ""
    Write-Host "=================================================" -ForegroundColor Magenta
    Write-Host $Title -ForegroundColor Magenta
    Write-Host "=================================================" -ForegroundColor Magenta
    Write-Host ""
}

# Function to check if gcloud is installed
function Test-GcloudInstallation {
    Write-Verbose "Checking for Google Cloud SDK installation..."
    
    try {
        $gcloudVersion = & gcloud version 2>$null
        if ($LASTEXITCODE -eq 0) {
            Write-Success "Google Cloud SDK is installed"
            return $true
        }
    }
    catch {
        Write-Verbose "Error checking gcloud version: $_"
    }
    
    Write-Error "Google Cloud SDK (gcloud) is not installed or not in PATH"
    Write-Info "Please install it from: https://cloud.google.com/sdk/docs/install"
    return $false
}

# Function to check if user is authenticated
function Test-GcloudAuthentication {
    Write-Verbose "Checking Google Cloud authentication..."
    
    try {
        $authAccounts = & gcloud auth list --filter=status:ACTIVE --format="value(account)" 2>$null
        if ($LASTEXITCODE -eq 0 -and $authAccounts) {
            Write-Success "Google Cloud authentication is active"
            return $true
        }
    }
    catch {
        Write-Verbose "Error checking authentication: $_"
    }
    
    Write-Error "No active Google Cloud authentication found"
    Write-Info "Please run: gcloud auth login"
    return $false
}

# Function to check if project exists and is accessible
function Test-ProjectAccess {
    param([string]$ProjectId)
    
    Write-Verbose "Checking access to project: $ProjectId"
    
    try {
        $null = & gcloud projects describe $ProjectId 2>$null
        if ($LASTEXITCODE -eq 0) {
            Write-Success "Project '$ProjectId' is accessible"
            
            # Set the current project
            $null = & gcloud config set project $ProjectId 2>$null
            if ($LASTEXITCODE -eq 0) {
                Write-Success "Project context set to '$ProjectId'"
                return $true
            } else {
                Write-Error "Failed to set project context to '$ProjectId'"
                return $false
            }
        }
    }
    catch {
        Write-Verbose "Error checking project access: $_"
    }
    
    Write-Error "Project '$ProjectId' not found or not accessible"
    Write-Info "Please check the project ID and your permissions"
    return $false
}

# Function to check if a service is already enabled
function Test-ServiceEnabled {
    param([string]$ServiceName)
    
    Write-Verbose "Checking if service '$ServiceName' is enabled..."
    
    try {
        $enabledServices = & gcloud services list --enabled --project=$ProjectId --filter="name:$ServiceName" --format="value(name)" 2>$null
        if ($LASTEXITCODE -eq 0 -and $enabledServices -contains $ServiceName) {
            return $true
        }
    }
    catch {
        Write-Verbose "Error checking service status: $_"
    }
    
    return $false
}

# Function to enable a single service with retry logic
function Enable-GcpService {
    param([string]$ServiceName)
    
    $attempt = 1
    
    while ($attempt -le $script:RetryCount) {
        Write-Verbose "Attempt $attempt/$($script:RetryCount) to enable $ServiceName"
        
        try {
            $null = & gcloud services enable $ServiceName --project=$ProjectId 2>$null
            if ($LASTEXITCODE -eq 0) {
                return $true
            }
        }
        catch {
            Write-Verbose "Error enabling service: $_"
        }
        
        if ($attempt -lt $script:RetryCount) {
            Write-Warning "Failed to enable $ServiceName (attempt $attempt/$($script:RetryCount)). Retrying in $script:RetryDelay seconds..."
            Start-Sleep -Seconds $script:RetryDelay
        }
        
        $attempt++
    }
    
    return $false
}

# Function to enable all required services
function Enable-RequiredServices {
    Write-Header "Enabling Google Cloud Services"
    
    $totalServices = $script:RequiredServices.Count
    $currentService = 0
    
    foreach ($service in $script:RequiredServices) {
        $currentService++
        $progressPercent = [math]::Round(($currentService / $totalServices) * 100, 0)
        
        Write-Progress -Activity "Enabling Google Cloud Services" -Status "Processing service ${currentService}/${totalServices}: ${service}" -PercentComplete $progressPercent
        Write-Info "Processing service ${currentService}/${totalServices}: ${service}"
        
        if (Test-ServiceEnabled $service) {
            Write-Success "$service is already enabled"
            $script:EnabledServices += "$service (already enabled)"
        } else {
            Write-Info "Enabling $service..."
            if (Enable-GcpService $service) {
                Write-Success "$service enabled successfully"
                $script:EnabledServices += $service
            } else {
                Write-Error "Failed to enable $service after $script:RetryCount attempts"
                $script:FailedServices += $service
            }
        }
        
        Write-Host ""
    }
    
    Write-Progress -Activity "Enabling Google Cloud Services" -Completed
}

# Function to verify services are enabled
function Verify-ServicesEnabled {
    Write-Header "Verifying Service Enablement"
    
    $verificationPassed = $true
    
    foreach ($service in $script:RequiredServices) {
        if (Test-ServiceEnabled $service) {
            Write-Success "$service is enabled"
        } else {
            Write-Error "$service is NOT enabled"
            $verificationPassed = $false
        }
    }
    
    if ($verificationPassed) {
        Write-Success "All required services are enabled!"
        return $true
    } else {
        Write-Error "Some services are not enabled. Please check the failed services above."
        return $false
    }
}

# Function to display summary report
function Show-SummaryReport {
    Write-Header "Summary Report"
    
    Write-Info "Project: $ProjectId"
    Write-Info "Total required services: $($script:RequiredServices.Count)"
    Write-Info "Successfully enabled: $($script:EnabledServices.Count)"
    Write-Info "Failed to enable: $($script:FailedServices.Count)"
    Write-Host ""
    
    if ($script:EnabledServices.Count -gt 0) {
        Write-Host "Successfully Enabled Services:" -ForegroundColor Green
        foreach ($service in $script:EnabledServices) {
            Write-Host "  [OK] $service" -ForegroundColor Green
        }
        Write-Host ""
    }
    
    if ($script:FailedServices.Count -gt 0) {
        Write-Host "Failed Services:" -ForegroundColor Red
        foreach ($service in $script:FailedServices) {
            Write-Host "  [FAIL] $service" -ForegroundColor Red
        }
        Write-Host ""
        Write-Warning "Please manually enable the failed services or check your permissions"
    }
    
    if ($script:FailedServices.Count -eq 0) {
        Write-Host "All services are ready for KKT web application deployment!" -ForegroundColor Green
    } else {
        Write-Host "Some services need attention before proceeding with deployment" -ForegroundColor Yellow
    }
}

# Main execution
function Main {
    Write-Header "Google Cloud Services Enablement Script"
    Write-Host "This script will enable all required services for KKT web application deployment"
    Write-Host "Target project: $ProjectId"
    Write-Host ""
    
    # Check prerequisites
    Write-Header "Checking Prerequisites"
    
    if (-not (Test-GcloudInstallation)) {
        exit 1
    }
    
    if (-not (Test-GcloudAuthentication)) {
        exit 1
    }
    
    if (-not (Test-ProjectAccess $ProjectId)) {
        exit 1
    }
    
    # Enable services
    Enable-RequiredServices
    
    # Verify services
    $verificationResult = Verify-ServicesEnabled
    
    # Display summary
    Show-SummaryReport
    
    # Exit with appropriate code
    if ($script:FailedServices.Count -eq 0 -and $verificationResult) {
        exit 0
    } else {
        exit 1
    }
}

# Execute main function
try {
    Main
}
catch {
    Write-Error "An unexpected error occurred: $_"
    Write-Info "Stack trace: $($_.ScriptStackTrace)"
    exit 1
}