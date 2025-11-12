<#
.SYNOPSIS
    Comprehensive Google Cloud services enablement and verification script with user interaction.

.DESCRIPTION
    This PowerShell script provides an interactive workflow to enable and verify all required Google Cloud Platform services
    for the KKT web application deployment. It includes user prompts, progress indicators, error handling, retry logic,
    and comprehensive verification of services and prerequisites.

.PARAMETER ProjectId
    The Google Cloud project ID. Defaults to "gaia-capstone6-prd".

.PARAMETER Region
    The Google Cloud region. Defaults to "us-central1".

.PARAMETER RepositoryName
    The Artifact Registry repository name. Defaults to "kkt-repo".

.EXAMPLE
    .\enable-and-verify-services.ps1
    
    Runs the interactive script with default project settings.

.EXAMPLE
    .\enable-and-verify-services.ps1 -ProjectId "my-custom-project" -Region "us-west1"
    
    Runs the interactive script with custom project and region.

.NOTES
    File Name      : enable-and-verify-services.ps1
    Prerequisite   : Google Cloud SDK (gcloud) must be installed and authenticated
    Execution Policy: May need to run: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory=$false)]
    [string]$ProjectId = "gaia-capstone6-prd",
    
    [Parameter(Mandatory=$false)]
    [string]$Region = "us-central1",
    
    [Parameter(Mandatory=$false)]
    [string]$RepositoryName = "kkt-repo"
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
$script:VerificationResults = @()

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

# Function to get user confirmation
function Get-UserConfirmation {
    param([string]$Prompt)
    
    do {
        Write-Host "$Prompt (Y/N): " -ForegroundColor Yellow -NoNewline
        $response = Read-Host
        $response = $response.ToUpper().Trim()
        
        if ($response -eq "Y" -or $response -eq "YES") {
            return $true
        }
        elseif ($response -eq "N" -or $response -eq "NO") {
            return $false
        }
        else {
            Write-Warning "Please enter Y or N"
        }
    } while ($true)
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

# Function to create Artifact Registry repository
function New-ArtifactRegistryRepository {
    Write-Info "Creating Artifact Registry repository: $RepositoryName"
    
    $attempt = 1
    
    while ($attempt -le $script:RetryCount) {
        Write-Verbose "Attempt $attempt/$($script:RetryCount) to create repository"
        
        try {
            $null = & gcloud artifacts repositories create $RepositoryName --repository-format=docker --location=$Region --project=$ProjectId 2>$null
            if ($LASTEXITCODE -eq 0) {
                Write-Success "Artifact Registry repository '$RepositoryName' created successfully"
                return $true
            }
        }
        catch {
            Write-Verbose "Error creating repository: $_"
        }
        
        if ($attempt -lt $script:RetryCount) {
            Write-Warning "Failed to create repository (attempt $attempt/$($script:RetryCount)). Retrying in $script:RetryDelay seconds..."
            Start-Sleep -Seconds $script:RetryDelay
        }
        
        $attempt++
    }
    
    Write-Error "Failed to create Artifact Registry repository after $script:RetryCount attempts"
    return $false
}

# Function to check if Artifact Registry repository exists
function Test-ArtifactRegistryRepository {
    Write-Verbose "Checking if Artifact Registry repository '$RepositoryName' exists..."
    
    try {
        $null = & gcloud artifacts repositories describe $RepositoryName --location=$Region --project=$ProjectId 2>$null
        if ($LASTEXITCODE -eq 0) {
            return $true
        }
    }
    catch {
        Write-Verbose "Error checking repository: $_"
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
    
    # Create Artifact Registry repository
    Write-Header "Creating Artifact Registry Repository"
    
    if (Test-ArtifactRegistryRepository) {
        Write-Success "Artifact Registry repository '$RepositoryName' already exists"
        $script:EnabledServices += "Artifact Registry repository (already exists)"
    } else {
        if (New-ArtifactRegistryRepository) {
            $script:EnabledServices += "Artifact Registry repository"
        } else {
            $script:FailedServices += "Artifact Registry repository"
        }
    }
}

# Function to verify Cloud SQL instance
function Test-CloudSqlInstance {
    Write-Info "Checking for Cloud SQL instances..."
    
    try {
        $instances = & gcloud sql instances list --project=$ProjectId --format="value(name)" 2>$null
        if ($LASTEXITCODE -eq 0 -and $instances) {
            Write-Success "Found Cloud SQL instance(s): $($instances -join ', ')"
            $script:VerificationResults += "Cloud SQL instances: FOUND"
            return $true
        } else {
            Write-Warning "No Cloud SQL instances found"
            $script:VerificationResults += "Cloud SQL instances: NOT FOUND"
            return $false
        }
    }
    catch {
        Write-Verbose "Error checking Cloud SQL instances: $_"
        Write-Error "Failed to check Cloud SQL instances"
        $script:VerificationResults += "Cloud SQL instances: ERROR"
        return $false
    }
}

# Function to verify billing is enabled
function Test-BillingEnabled {
    Write-Info "Checking if billing is enabled for the project..."
    
    try {
        $billingInfo = & gcloud beta billing projects describe $ProjectId --format="value(billingEnabled)" 2>$null
        if ($LASTEXITCODE -eq 0 -and $billingInfo -eq "True") {
            Write-Success "Billing is enabled for project '$ProjectId'"
            $script:VerificationResults += "Billing: ENABLED"
            return $true
        } else {
            Write-Error "Billing is not enabled for project '$ProjectId'"
            $script:VerificationResults += "Billing: NOT ENABLED"
            return $false
        }
    }
    catch {
        Write-Verbose "Error checking billing status: $_"
        Write-Error "Failed to check billing status"
        $script:VerificationResults += "Billing: ERROR"
        return $false
    }
}

# Function to verify APIs are enabled
function Test-ServicesEnabled {
    Write-Header "Verifying Service Enablement"
    
    $verificationPassed = $true
    
    foreach ($service in $script:RequiredServices) {
        if (Test-ServiceEnabled $service) {
            Write-Success "$service is enabled"
            $script:VerificationResults += "$service" + ": ENABLED"
        } else {
            Write-Error "$service is NOT enabled"
            $script:VerificationResults += "$service" + ": NOT ENABLED"
            $verificationPassed = $false
        }
    }
    
    # Verify Artifact Registry repository
    Write-Info "Verifying Artifact Registry repository..."
    if (Test-ArtifactRegistryRepository) {
        Write-Success "Artifact Registry repository '$RepositoryName' exists"
        $script:VerificationResults += "Artifact Registry repository: EXISTS"
    } else {
        Write-Error "Artifact Registry repository '$RepositoryName' does not exist"
        $script:VerificationResults += "Artifact Registry repository: NOT FOUND"
        $verificationPassed = $false
    }
    
    if ($verificationPassed) {
        Write-Success "All required services are enabled!"
        return $true
    } else {
        Write-Error "Some services are not enabled. Please check the failed services above."
        return $false
    }
}

# Function to run comprehensive verification
function Invoke-ComprehensiveVerification {
    Write-Header "Running Comprehensive Verification"
    
    $allChecksPassed = $true
    
    # Check services
    $servicesResult = Test-ServicesEnabled
    if (-not $servicesResult) {
        $allChecksPassed = $false
    }
    
    # Check billing
    $billingResult = Test-BillingEnabled
    if (-not $billingResult) {
        $allChecksPassed = $false
    }
    
    # Check Cloud SQL instances
    $cloudSqlResult = Test-CloudSqlInstance
    # Note: Cloud SQL instance might not exist yet, so we don't fail the entire verification
    
    # Check project permissions
    Write-Info "Checking project permissions..."
    try {
        $null = & gcloud projects get-iam-policy $ProjectId --format=json 2>$null
        if ($LASTEXITCODE -eq 0) {
            Write-Success "Project permissions are accessible"
            $script:VerificationResults += "Project permissions: ACCESSIBLE"
        } else {
            Write-Warning "Cannot access project permissions"
            $script:VerificationResults += "Project permissions: LIMITED"
        }
    }
    catch {
        Write-Verbose "Error checking project permissions: $_"
        $script:VerificationResults += "Project permissions: ERROR"
    }
    
    return $allChecksPassed
}

# Function to display summary report
function Show-SummaryReport {
    param([bool]$EnablementPhase, [bool]$VerificationResult)
    
    Write-Header "Summary Report"
    
    Write-Info "Project: $ProjectId"
    Write-Info "Region: $Region"
    Write-Info "Repository: $RepositoryName"
    Write-Host ""
    
    if ($EnablementPhase) {
        Write-Info "Total required services: $($script:RequiredServices.Count)"
        Write-Info "Successfully enabled: $($script:EnabledServices.Count)"
        Write-Info "Failed to enable: $($script:FailedServices.Count)"
        Write-Host ""
        
        if ($script:EnabledServices.Count -gt 0) {
            Write-Host "Successfully Enabled Services/Resources:" -ForegroundColor Green
            foreach ($service in $script:EnabledServices) {
                Write-Host "  [OK] $service" -ForegroundColor Green
            }
            Write-Host ""
        }
        
        if ($script:FailedServices.Count -gt 0) {
            Write-Host "Failed Services/Resources:" -ForegroundColor Red
            foreach ($service in $script:FailedServices) {
                Write-Host "  [FAIL] $service" -ForegroundColor Red
            }
            Write-Host ""
        }
    }
    
    Write-Host "Verification Results:" -ForegroundColor Cyan
    foreach ($result in $script:VerificationResults) {
        if ($result -like "*: ENABLED*" -or $result -like "*: EXISTS*" -or $result -like "*: FOUND*" -or $result -like "*: ACCESSIBLE*") {
            Write-Host "  [OK] $result" -ForegroundColor Green
        } elseif ($result -like "*: NOT ENABLED*" -or $result -like "*: NOT FOUND*" -or $result -like "*: ERROR*") {
            Write-Host "  [FAIL] $result" -ForegroundColor Red
        } else {
            Write-Host "  [WARN] $result" -ForegroundColor Yellow
        }
    }
    Write-Host ""
    
    # Overall status
    if ($script:FailedServices.Count -eq 0 -and $VerificationResult) {
        Write-Host "🎉 All services are ready for KKT web application deployment!" -ForegroundColor Green
        Write-Host ""
        Write-Host "Next steps:" -ForegroundColor Green
        Write-Host "1. Deploy your application to Cloud Run" -ForegroundColor White
        Write-Host "2. Configure your Cloud SQL instance if not already done" -ForegroundColor White
        Write-Host "3. Set up environment variables for your deployment" -ForegroundColor White
    } else {
        Write-Host "⚠️  Some services need attention before proceeding with deployment" -ForegroundColor Yellow
        Write-Host ""
        Write-Host "Troubleshooting suggestions:" -ForegroundColor Yellow
        Write-Host "1. Ensure you have the necessary permissions:" -ForegroundColor White
        Write-Host "   - Service Usage Admin" -ForegroundColor White
        Write-Host "   - Artifact Registry Admin" -ForegroundColor White
        Write-Host "   - Cloud Build Admin" -ForegroundColor White
        Write-Host "2. Check if billing is enabled for the project" -ForegroundColor White
        Write-Host "3. Verify your gcloud authentication: gcloud auth list" -ForegroundColor White
        Write-Host "4. Set the correct project: gcloud config set project $ProjectId" -ForegroundColor White
    }
}

# Main execution
function Main {
    Write-Header "Google Cloud Services Enablement and Verification Script"
    Write-Host "This script provides an interactive workflow to enable and verify all required Google Cloud services"
    Write-Host "for the KKT web application deployment."
    Write-Host ""
    Write-Host "Configuration:" -ForegroundColor Cyan
    Write-Host "  Project ID: $ProjectId" -ForegroundColor White
    Write-Host "  Region: $Region" -ForegroundColor White
    Write-Host "  Repository: $RepositoryName" -ForegroundColor White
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
    
    # User interaction for enablement
    Write-Host ""
    $enableServices = Get-UserConfirmation "Do you want to enable all required Google Cloud services?"
    
    $enablementPhase = $false
    $verificationResult = $false
    
    if ($enableServices) {
        Write-Header "Service Enablement Phase"
        Write-Info "Proceeding with service enablement..."
        
        # Enable services
        Enable-RequiredServices
        $enablementPhase = $true
        
        Write-Success "Service enablement phase completed. Starting verification..."
        Start-Sleep -Seconds 2
    } else {
        Write-Info "Skipping service enablement. Proceeding directly to verification..."
        Start-Sleep -Seconds 2
    }
    
    # Always run verification
    Write-Header "Verification Phase"
    Write-Info "Running comprehensive verification of services and prerequisites..."
    
    $verificationResult = Invoke-ComprehensiveVerification
    
    # Display summary
    Show-SummaryReport -EnablementPhase $enablementPhase -VerificationResult $verificationResult
    
    # Exit with appropriate code
    if ($script:FailedServices.Count -eq 0 -and $verificationResult) {
        Write-Host ""
        Write-Success "Script completed successfully!"
        exit 0
    } else {
        Write-Host ""
        Write-Warning "Script completed with issues. Please review the summary above."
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