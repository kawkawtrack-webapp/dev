# KawKaw Track - Cloud Run Deployment Fix Script

param(
    [Parameter(Mandatory=$false)]
    [string]$ServiceName = "kaw-kaw-track-api",
    
    [Parameter(Mandatory=$false)]
    [string]$ProjectId = "gaia-capstone6-prd",
    
    [Parameter(Mandatory=$false)]
    [string]$Region = "us-central1",
    
    [Parameter(Mandatory=$false)]
    [string]$EnvFile = ".env"
)

# Helper function to write colored output
function Write-ColorOutput {
    param(
        [string]$Message,
        [string]$Color = "White"
    )
    Write-Host $Message -ForegroundColor $Color
}

# Helper function to check if gcloud is installed and authenticated
function Test-GcloudSetup {
    Write-ColorOutput "Checking Google Cloud setup..." "Cyan"
    
    try {
        $gcloudVersion = gcloud version --format='value(version)' 2>$null
        if ($gcloudVersion) {
            Write-ColorOutput "✓ gcloud version: $gcloudVersion" "Green"
        } else {
            Write-ColorOutput "✗ gcloud not found. Please install Google Cloud SDK." "Red"
            exit 1
        }
    } catch {
        Write-ColorOutput "✗ Error checking gcloud: $_" "Red"
        exit 1
    }
    
    try {
        $currentProject = gcloud config get-value project 2>$null
        if ($currentProject) {
            Write-ColorOutput "✓ Current project: $currentProject" "Green"
            if ($currentProject -ne $ProjectId) {
                Write-ColorOutput "Setting project to: $ProjectId" "Yellow"
                gcloud config set project $ProjectId
            }
        } else {
            Write-ColorOutput "Setting project to: $ProjectId" "Yellow"
            gcloud config set project $ProjectId
        }
    } catch {
        Write-ColorOutput "✗ Error setting project: $_" "Red"
        exit 1
    }
    
    try {
        $account = gcloud auth list --filter=status:ACTIVE --format='value(account)' 2>$null
        if ($account) {
            Write-ColorOutput "✓ Authenticated as: $account" "Green"
        } else {
            Write-ColorOutput "✗ Not authenticated. Please run 'gcloud auth login'" "Red"
            exit 1
        }
    } catch {
        Write-ColorOutput "✗ Error checking authentication: $_" "Red"
        exit 1
    }
}

# Function to read environment variables from .env file
function Get-EnvVariables {
    param([string]$FilePath)
    
    try {
        $envVars = @{}
        
        if (Test-Path $FilePath) {
            Write-ColorOutput "Reading environment variables from $FilePath..." "Cyan"
            Get-Content $FilePath | ForEach-Object {
                if ($_ -match '^([^=]+)=(.*)$' -and -not $_.TrimStart().StartsWith('#')) {
                    $key = $matches[1].Trim()
                    $value = $matches[2].Trim()
                    $envVars[$key] = $value
                }
            }
            Write-ColorOutput "✓ Found $($envVars.Count) environment variables" "Green"
        } else {
            Write-ColorOutput "✗ Environment file not found: $FilePath" "Red"
            Write-ColorOutput "Please ensure the .env file exists with required variables." "Yellow"
        }
        
        return $envVars
    } catch {
        Write-ColorOutput "✗ Error reading environment file: $_" "Red"
        return @{}
    }
}

# Function to diagnose current service issues
function Get-ServiceDiagnosis {
    Write-ColorOutput "`n=== DIAGNOSING CLOUD RUN SERVICE ===" "Cyan"
    
    try {
        # Check if service exists
        $serviceInfo = gcloud run services describe $ServiceName --region=$Region --format='json' 2>$null
            
        if ($serviceInfo) {
            Write-ColorOutput "✓ Service '$ServiceName' found" "Green"
            
            # Check service status
            $status = $serviceInfo.status.latestReadyRevisionName
            if ($status) {
                Write-ColorOutput "✓ Service status: Ready" "Green"
            } else {
                Write-ColorOutput "✗ Service not ready" "Red"
            }
            
            # Check URL
            $url = $serviceInfo.status.url
            if ($url) {
                Write-ColorOutput "✓ Service URL: $url" "Green"
                
                # Test accessibility
                try {
                    $response = Invoke-WebRequest -Uri $url -Method GET -TimeoutSec 10 -ErrorAction Stop
                    if ($response.StatusCode -eq 200) {
                        Write-ColorOutput "✓ Service is accessible (HTTP 200)" "Green"
                    } elseif ($response.StatusCode -eq 403) {
                        Write-ColorOutput "✗ Service returns 403 Forbidden (authentication issue)" "Red"
                    } else {
                        Write-ColorOutput "? Service returns HTTP $($response.StatusCode)" "Yellow"
                    }
                } catch {
                    Write-ColorOutput "✗ Service not accessible: $_" "Red"
                }
            } else {
                Write-ColorOutput "✗ No service URL found" "Red"
            }
            
            # Check environment variables
            $envVars = $serviceInfo.spec.template.spec.containers[0].env
            if ($envVars.Count -gt 0) {
                Write-ColorOutput "✓ Found $($envVars.Count) environment variables" "Green"
            } else {
                Write-ColorOutput "✗ No environment variables found" "Red"
            }
            
            # Check authentication
            $authPolicy = $serviceInfo.spec.template.metadata.annotations | Where-Object { $_ -match "run.googleapis.com/ingress" }
            if ($authPolicy) {
                Write-ColorOutput "✓ Authentication policy found: $authPolicy" "Green"
            } else {
                Write-ColorOutput "? No explicit authentication policy found" "Yellow"
            }
            
            # Check recent logs
            Write-ColorOutput "`nChecking recent logs..." "Cyan"
            $logs = gcloud logging read "resource.type=cloud_run_revision AND resource.labels.service_name=$ServiceName" --limit=5 --format='table(timestamp,textPayload)' --freshness=1h 2>$null
                
            if ($logs) {
                Write-ColorOutput "✓ Found recent log entries" "Green"
                $logs
            } else {
                Write-ColorOutput "✗ No recent log activity found" "Red"
            }
            
        } else {
            Write-ColorOutput "✗ Service '$ServiceName' not found" "Red"
        }
    } catch {
        Write-ColorOutput "✗ Error diagnosing service: $_" "Red"
    }
}

# Function to fix environment variables
function Fix-EnvironmentVariables {
    param([hashtable]$EnvVars)
    
    Write-ColorOutput "`n=== FIXING ENVIRONMENT VARIABLES ===" "Cyan"
    
    if ($EnvVars.Count -eq 0) {
        Write-ColorOutput "✗ No environment variables to configure" "Red"
        return
    }
    
    # Prepare environment variables for Cloud Run
    $cloudRunEnvVars = @()
    
    # Core required variables for Cloud Run
    $requiredVars = @(
        "GEMINI_API_KEY",
        "JWT_SECRET", 
        "JWT_EXPIRES_IN",
        "DB_TYPE",
        "CLOUD_SQL_CONNECTION_NAME",
        "CLOUD_SQL_DB_NAME",
        "CLOUD_SQL_DB_USER",
        "CLOUD_SQL_DB_PASSWORD",
        "CLOUD_SQL_CONNECTION_METHOD",
        "CLOUD_SQL_PUBLIC_IP",
        "CLOUD_SQL_INSTANCE_ID"
    )
    
    foreach ($var in $requiredVars) {
        if ($EnvVars.ContainsKey($var)) {
            $value = $EnvVars[$var]
            if ($value -and $value -ne "YOUR_$var" -and $value -ne "YOUR_SUPER_SECRET_KEY") {
                $cloudRunEnvVars += "$var=$value"
                Write-ColorOutput "✓ Adding $var" "Green"
            } else {
                Write-ColorOutput "✗ Missing or placeholder value for $var" "Red"
            }
        } else {
            Write-ColorOutput "✗ Variable $var not found in .env file" "Red"
        }
    }
    
    if ($cloudRunEnvVars.Count -gt 0) {
        try {
            Write-ColorOutput "Updating environment variables for service '$ServiceName'..." "Yellow"
            
            $envArgs = $cloudRunEnvVars -join ","
            
            gcloud run services update $ServiceName --region=$Region --set-env-vars=$envArgs --update-env-vars=$envArgs
                
            Write-ColorOutput "✓ Environment variables updated successfully" "Green"
        } catch {
            Write-ColorOutput "✗ Error updating environment variables: $_" "Red"
        }
    } else {
        Write-ColorOutput "✗ No valid environment variables to set" "Red"
    }
}

# Function to fix authentication and access
function Fix-AuthenticationAccess {
    Write-ColorOutput "`n=== FIXING AUTHENTICATION AND ACCESS ===" "Cyan"
    
    try {
        # Check if service allows unauthenticated access
        $policy = gcloud run services get-iam-policy $ServiceName --region=$Region --format='json' 2>$null
            
        $hasPublicAccess = $policy.bindings | Where-Object { $_.members -contains "allUsers" -and $_.role -eq "roles/run.invoker" }
        
        if (-not $hasPublicAccess) {
            Write-ColorOutput "Granting public access to service..." "Yellow"
            
            gcloud run services add-iam-policy-binding $ServiceName --region=$Region --member="allUsers" --role="roles/run.invoker"
                
            Write-ColorOutput "✓ Public access granted" "Green"
        } else {
            Write-ColorOutput "✓ Service already has public access" "Green"
        }
        
        # Check ingress settings
        $serviceInfo = gcloud run services describe $ServiceName --region=$Region --format='json' 2>$null
            
        $ingress = $serviceInfo.spec.template.metadata.annotations | Where-Object { $_ -match "run.googleapis.com/ingress" }
        
        if ($ingress -and $ingress -match "all") {
            Write-ColorOutput "✓ Service allows all traffic" "Green"
        } else {
            Write-ColorOutput "Setting service to allow all traffic..." "Yellow"
            
            gcloud run services update $ServiceName --region=$Region --ingress=all
                
            Write-ColorOutput "✓ Ingress updated to allow all traffic" "Green"
        }
        
    } catch {
        Write-ColorOutput "✗ Error fixing authentication: $_" "Red"
    }
}

# Function to fix service configuration
function Fix-ServiceConfiguration {
    Write-ColorOutput "`n=== FIXING SERVICE CONFIGURATION ===" "Cyan"
    
    try {
        # Get current service configuration
        $serviceInfo = gcloud run services describe $ServiceName --region=$Region --format='json' 2>$null
            
        if ($serviceInfo) {
            # Check memory and CPU settings
            $memory = $serviceInfo.spec.template.spec.containers[0].resources.limits.memory
            $cpu = $serviceInfo.spec.template.spec.containers[0].resources.limits.cpu
            
            Write-ColorOutput "Current memory: $memory" "White"
            Write-ColorOutput "Current CPU: $cpu" "White"
            
            # Set appropriate resource limits if not configured
            if (-not $memory -or $memory -eq "256Mi") {
                Write-ColorOutput "Updating memory to 512Mi..." "Yellow"
                gcloud run services update $ServiceName --region=$Region --memory=512Mi
                Write-ColorOutput "✓ Memory updated" "Green"
            }
            
            if (-not $cpu -or $cpu -eq "1000m") {
                Write-ColorOutput "Updating CPU to 1000m..." "Yellow"
                gcloud run services update $ServiceName --region=$Region --cpu=1000m
                Write-ColorOutput "✓ CPU updated" "Green"
            }
            
            # Set concurrency and timeout
            Write-ColorOutput "Setting concurrency and timeout..." "Yellow"
            gcloud run services update $ServiceName --region=$Region --concurrency=80 --timeout=300s
                
            Write-ColorOutput "✓ Concurrency and timeout updated" "Green"
            
            # Enable auto-scaling
            Write-ColorOutput "Configuring auto-scaling..." "Yellow"
            gcloud run services update $ServiceName --region=$Region --min-instances=0 --max-instances=10
                
            Write-ColorOutput "✓ Auto-scaling configured" "Green"
        }
        
    } catch {
        Write-ColorOutput "✗ Error fixing service configuration: $_" "Red"
    }
}

# Function to trigger redeployment
function Start-Redeployment {
    Write-ColorOutput "`n=== TRIGGERING REDEPLOYMENT ===" "Cyan"
    
    try {
        Write-ColorOutput "Starting new deployment..." "Yellow"
        
        # Get the latest deployment
        $deployments = gcloud run services describe $ServiceName --region=$Region --format='value(status.latestReadyRevisionName)' 2>$null
            
        if ($deployments) {
            # Trigger a new deployment by updating with no changes
            gcloud run services update $ServiceName --region=$Region --no-traffic-tagging
                
            Write-ColorOutput "✓ New deployment triggered" "Green"
            
            # Wait for deployment to complete
            Write-ColorOutput "Waiting for deployment to complete..." "Yellow"
            Start-Sleep -Seconds 30
            
            # Check deployment status
            $status = gcloud run services describe $ServiceName --region=$Region --format='value(status.latestReadyRevisionName)' 2>$null
                
            if ($status -and $status -ne $deployments) {
                Write-ColorOutput "✓ Deployment completed successfully" "Green"
                Write-ColorOutput "New revision: $status" "White"
            } else {
                Write-ColorOutput "? Deployment may still be in progress" "Yellow"
            }
        }
        
    } catch {
        Write-ColorOutput "✗ Error during redeployment: $_" "Red"
    }
}

# Function to verify fixes
function Test-Fixes {
    Write-ColorOutput "`n=== VERIFYING FIXES ===" "Cyan"
    
    try {
        # Wait a moment for changes to propagate
        Start-Sleep -Seconds 10
        
        # Get service URL
        $serviceUrl = gcloud run services describe $ServiceName --region=$Region --format='value(status.url)' 2>$null
            
        if ($serviceUrl) {
            Write-ColorOutput "Testing service accessibility..." "Yellow"
            
            try {
                $response = Invoke-WebRequest -Uri $serviceUrl -Method GET -TimeoutSec 15 -ErrorAction Stop
                if ($response.StatusCode -eq 200) {
                    Write-ColorOutput "✓ Service is now accessible (HTTP 200)" "Green"
                } else {
                    Write-ColorOutput "? Service returns HTTP $($response.StatusCode)" "Yellow"
                }
            } catch {
                Write-ColorOutput "✗ Service still not accessible: $_" "Red"
            }
            
            # Test health endpoint if available
            try {
                $healthResponse = Invoke-WebRequest -Uri "$serviceUrl/health" -Method GET -TimeoutSec 15 -ErrorAction Stop
                if ($healthResponse.StatusCode -eq 200) {
                    Write-ColorOutput "✓ Health endpoint responding" "Green"
                }
            } catch {
                Write-ColorOutput "? Health endpoint not available or not responding" "Yellow"
            }
        }
        
        # Check environment variables
        Write-ColorOutput "Verifying environment variables..." "Yellow"
        $envCheck = gcloud run services describe $ServiceName --region=$Region --format='value(spec.template.spec.containers[0].env)' 2>$null
            
        if ($envCheck) {
            Write-ColorOutput "✓ Environment variables are configured" "Green"
        } else {
            Write-ColorOutput "✗ Environment variables still missing" "Red"
        }
        
        # Check recent logs
        Write-ColorOutput "Checking for recent log activity..." "Yellow"
        $logs = gcloud logging read "resource.type=cloud_run_revision AND resource.labels.service_name=$ServiceName" --limit=3 --format='table(timestamp,textPayload)' --freshness=10m 2>$null
            
        if ($logs) {
            Write-ColorOutput "✓ Recent log activity found" "Green"
            $logs
        } else {
            Write-ColorOutput "? No recent log activity (may need more time)" "Yellow"
        }
        
    } catch {
        Write-ColorOutput "✗ Error during verification: $_" "Red"
    }
}

# Main execution
function Main {
    Write-ColorOutput "=== KAWKAW TRACK - CLOUD RUN DEPLOYMENT FIX ===" "Cyan"
    Write-ColorOutput "Service: $ServiceName" "White"
    Write-ColorOutput "Project: $ProjectId" "White"
    Write-ColorOutput "Region: $Region" "White"
    Write-ColorOutput "Environment file: $EnvFile" "White"
    
    # Step 1: Check gcloud setup
    Test-GcloudSetup
    
    # Step 2: Read environment variables
    $envVars = Get-EnvVariables -FilePath $EnvFile
    
    # Step 3: Diagnose current issues
    Get-ServiceDiagnosis
    
    # Step 4: Fix environment variables
    Fix-EnvironmentVariables -EnvVars $envVars
    
    # Step 5: Fix authentication and access
    Fix-AuthenticationAccess
    
    # Step 6: Fix service configuration
    Fix-ServiceConfiguration
    
    # Step 7: Trigger redeployment
    Start-Redeployment
    
    # Step 8: Verify fixes
    Test-Fixes
    
    Write-ColorOutput "`n=== FIX PROCESS COMPLETED ===" "Cyan"
    Write-ColorOutput "If issues persist, check the Cloud Console for detailed logs:" "Yellow"
    Write-ColorOutput "https://console.cloud.google.com/run/detail/$Region/$ServiceName/logs?project=$ProjectId" "White"
}

# Execute main function
try {
    Main
} catch {
    Write-ColorOutput "✗ Fatal error in main execution: $_" "Red"
    exit 1
}
