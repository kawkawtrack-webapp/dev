# Verify-CloudRun-Deployment.ps1
# Comprehensive script to verify KKT web application deployment to Cloud Run

param(
    [Parameter(Mandatory=$false)]
    [string]$ServiceUrl,
    
    [Parameter(Mandatory=$false)]
    [string]$ProjectId,
    
    [Parameter(Mandatory=$false)]
    [string]$Region = "us-central1",
    
    [Parameter(Mandatory=$false)]
    [string]$ServiceName = "kktweb-app",
    
    [Parameter(Mandatory=$false)]
    [switch]$SkipGcloudCheck = $false,
    
    [Parameter(Mandatory=$false)]
    [switch]$Detailed = $false
)

# Color codes for output
$Colors = @{
    Success = "Green"
    Failure = "Red"
    Warning = "Yellow"
    Info = "Cyan"
    Header = "Magenta"
    Detail = "White"
}

# Global variables for results
$TestResults = @()
$OverallSuccess = $true

# Helper function to write colored output
function Write-ColorOutput {
    param(
        [string]$Message,
        [string]$Color = "White",
        [switch]$NoNewline = $false
    )
    
    Write-Host $Message -ForegroundColor $Colors[$Color] -NoNewline:$NoNewline
}

# Helper function to write test result
function Write-TestResult {
    param(
        [string]$TestName,
        [bool]$Passed,
        [string]$Details = "",
        [string]$Suggestion = ""
    )
    
    $status = if ($Passed) { "PASS" } else { "FAIL" }
    $color = if ($Passed) { "Success" } else { "Failure" }
    
    Write-ColorOutput "[$status] " -Color $color -NoNewline
    Write-ColorOutput "$TestName" -Color "Detail"
    
    if ($Details) {
        Write-ColorOutput "    $Details" -Color "Info"
    }
    
    if (-not $Passed -and $Suggestion) {
        Write-ColorOutput "    Suggestion: $Suggestion" -Color "Warning"
    }
    
    # Add to results
    $TestResults += @{
        TestName = $TestName
        Passed = $Passed
        Details = $Details
        Suggestion = $Suggestion
    }
    
    if (-not $Passed) {
        $script:OverallSuccess = $false
    }
}

# Helper function to check if gcloud is installed and authenticated
function Test-GcloudSetup {
    Write-ColorOutput "`n=== Checking Google Cloud Setup ===" -Color "Header"
    
    try {
        $gcloudVersion = gcloud version --format="value('Google Cloud SDK')" 2>$null
        if ($gcloudVersion) {
            Write-TestResult "Google Cloud SDK Installation" $true "Version: $gcloudVersion"
        } else {
            Write-TestResult "Google Cloud SDK Installation" $false "gcloud not found" "Install Google Cloud SDK from https://cloud.google.com/sdk"
            return $false
        }
    } catch {
        Write-TestResult "Google Cloud SDK Installation" $false "gcloud not accessible" "Install Google Cloud SDK from https://cloud.google.com/sdk"
        return $false
    }
    
    try {
        $account = gcloud auth list --filter=status:ACTIVE --format="value(account)" 2>$null
        if ($account) {
            Write-TestResult "Google Cloud Authentication" $true "Authenticated as: $account"
        } else {
            Write-TestResult "Google Cloud Authentication" $false "No active account found" "Run 'gcloud auth login' to authenticate"
            return $false
        }
    } catch {
        Write-TestResult "Google Cloud Authentication" $false "Authentication check failed" "Run 'gcloud auth login' to authenticate"
        return $false
    }
    
    if (-not $ProjectId) {
        try {
            $ProjectId = gcloud config get-value project 2>$null
            if ($ProjectId) {
                Write-TestResult "Project ID Configuration" $true "Current project: $ProjectId"
            } else {
                Write-TestResult "Project ID Configuration" $false "No project configured" "Run 'gcloud config set project YOUR_PROJECT_ID' or provide -ProjectId parameter"
                return $false
            }
        } catch {
            Write-TestResult "Project ID Configuration" $false "Failed to get project ID" "Run 'gcloud config set project YOUR_PROJECT_ID' or provide -ProjectId parameter"
            return $false
        }
    }
    
    return $true
}

# Function to get Cloud Run service details
function Get-CloudRunServiceDetails {
    Write-ColorOutput "`n=== Checking Cloud Run Service ===" -Color "Header"
    
    try {
        # Get service information with better error handling
        $serviceJson = gcloud run services describe $ServiceName --region=$Region --format="json" 2>$null
        if (-not $serviceJson) {
            Write-TestResult "Cloud Run Service Exists" $false "Service $ServiceName not found in $Region" "Verify service name and region, or deploy the service first"
            return $null
        }
        
        # Parse JSON with error handling
        try {
            $serviceInfo = $serviceJson | ConvertFrom-Json
        } catch {
            Write-TestResult "JSON Parsing" $false "Failed to parse service JSON: $($_.Exception.Message)" "Attempting fallback methods"
            # Try alternative method to get basic service info
            return Get-CloudRunServiceDetailsFallback
        }
        
        if (-not $serviceInfo) {
            Write-TestResult "Cloud Run Service Exists" $false "Service $ServiceName not found in $Region" "Verify service name and region, or deploy the service first"
            return $null
        }
        
        # Extract service status with null checks
        $status = $null
        $url = $null
        $latestRevision = $null
        $readyRevision = $null
        
        try {
            if ($serviceInfo.status -and $serviceInfo.status.latestReadyCondition) {
                $status = $serviceInfo.status.latestReadyCondition.state
            }
        } catch {
            Write-ColorOutput "    Warning: Could not extract service status" -Color "Warning"
        }
        
        try {
            if ($serviceInfo.status) {
                $url = $serviceInfo.status.url
            }
        } catch {
            Write-ColorOutput "    Warning: Could not extract service URL" -Color "Warning"
        }
        
        try {
            if ($serviceInfo.status) {
                $latestRevision = $serviceInfo.status.latestCreatedRevisionName
                $readyRevision = $serviceInfo.status.latestReadyRevisionName
            }
        } catch {
            Write-ColorOutput "    Warning: Could not extract revision information" -Color "Warning"
        }
        
        Write-TestResult "Cloud Run Service Exists" $true "Service: $ServiceName in $Region"
        Write-TestResult "Service Status" ($status -eq "READY") "Status: $status"
        Write-TestResult "Service URL Available" (-not [string]::IsNullOrEmpty($url)) "URL: $url"
        Write-TestResult "Latest Revision Deployed" (-not [string]::IsNullOrEmpty($latestRevision)) "Revision: $latestRevision"
        Write-TestResult "Revision Ready" ($latestRevision -eq $readyRevision) "Latest: $latestRevision, Ready: $readyRevision"
        
        # Store URL for later use
        if (-not $ServiceUrl -and $url) {
            $script:ServiceUrl = $url
        }
        
        # Check service configuration with null checks
        $containerConcurrency = $null
        $memoryLimit = $null
        $cpuLimit = $null
        
        try {
            if ($serviceInfo.spec -and $serviceInfo.spec.template -and $serviceInfo.spec.template.spec) {
                $containerConcurrency = $serviceInfo.spec.template.spec.containerConcurrency
                
                if ($serviceInfo.spec.template.spec.containers -and $serviceInfo.spec.template.spec.containers.Count -gt 0) {
                    $container = $serviceInfo.spec.template.spec.containers[0]
                    if ($container.resources -and $container.resources.limits) {
                        $memoryLimit = $container.resources.limits.memory
                        $cpuLimit = $container.resources.limits.cpu
                    }
                }
            }
        } catch {
            Write-ColorOutput "    Warning: Could not extract service configuration" -Color "Warning"
        }
        
        Write-TestResult "Service Configuration" $true "Concurrency: $containerConcurrency, Memory: $memoryLimit, CPU: $cpuLimit"
        
        # Check environment variables with null checks
        $envVars = $null
        try {
            if ($serviceInfo.spec -and $serviceInfo.spec.template -and $serviceInfo.spec.template.spec -and
                $serviceInfo.spec.template.spec.containers -and $serviceInfo.spec.template.spec.containers.Count -gt 0) {
                $envVars = $serviceInfo.spec.template.spec.containers[0].env
            }
        } catch {
            Write-ColorOutput "    Warning: Could not extract environment variables" -Color "Warning"
        }
        
        if ($envVars) {
            Write-TestResult "Environment Variables" $true "$($envVars.Count) variables configured"
            if ($Detailed) {
                foreach ($envVar in $envVars) {
                    Write-ColorOutput "      $($envVar.name) = [MASKED]" -Color "Detail"
                }
            }
        } else {
            Write-TestResult "Environment Variables" $false "No environment variables found" "Check if required environment variables are set"
        }
        
        return $serviceInfo
    } catch {
        Write-TestResult "Cloud Run Service Check" $false "Failed to get service details: $($_.Exception.Message)" "Check if service exists and you have permissions"
        return $null
    }
}

# Fallback function to get basic service information using alternative methods
function Get-CloudRunServiceDetailsFallback {
    Write-ColorOutput "    Attempting fallback method to get service information..." -Color "Info"
    
    try {
        # Try to get service list and find our service
        $servicesJson = gcloud run services list --region=$Region --format="json" 2>$null
        if ($servicesJson) {
            try {
                $services = $servicesJson | ConvertFrom-Json
                $service = $services | Where-Object { $_.metadata.name -eq $ServiceName }
                
                if ($service) {
                    Write-TestResult "Cloud Run Service Exists (Fallback)" $true "Service: $ServiceName found in service list"
                    
                    # Extract basic info
                    $url = $service.status.url
                    if ($url) {
                        $script:ServiceUrl = $url
                        Write-TestResult "Service URL Available (Fallback)" $true "URL: $url"
                    }
                    
                    return $service
                }
            } catch {
                Write-ColorOutput "    Fallback method failed: $($_.Exception.Message)" -Color "Warning"
            }
        }
        
        # Last resort: try simple text-based parsing
        $serviceText = gcloud run services describe $ServiceName --region=$Region 2>$null
        if ($serviceText -and $serviceText.Contains($ServiceName)) {
            Write-TestResult "Cloud Run Service Exists (Text Parse)" $true "Service: $ServiceName found (basic verification)"
            
            # Try to extract URL using regex
            if ($serviceText -match 'URL:\s*(https://[^\s]+)') {
                $url = $matches[1]
                $script:ServiceUrl = $url
                Write-TestResult "Service URL Available (Text Parse)" $true "URL: $url"
            }
            
            return @{ metadata = @{ name = $ServiceName } } # Minimal object
        }
        
        Write-TestResult "Cloud Run Service Exists (All Methods)" $false "Service $ServiceName not found in $Region" "Verify service name and region, or deploy the service first"
        return $null
    } catch {
        Write-TestResult "Fallback Service Check" $false "All methods failed: $($_.Exception.Message)" "Manual verification required"
        return $null
    }
}

# Function to test service connectivity
function Test-ServiceConnectivity {
    Write-ColorOutput "`n=== Testing Service Connectivity ===" -Color "Header"
    
    if (-not $script:ServiceUrl) {
        Write-TestResult "Service URL Available" $false "No service URL found" "Ensure Cloud Run service is deployed and accessible"
        return $false
    }
    
    try {
        # Test basic connectivity
        $stopwatch = [System.Diagnostics.Stopwatch]::StartNew()
        $response = Invoke-WebRequest -Uri $script:ServiceUrl -Method GET -TimeoutSec 30 -UseBasicParsing
        $stopwatch.Stop()
        
        $responseTime = $stopwatch.ElapsedMilliseconds
        $statusCode = $response.StatusCode
        
        Write-TestResult "Basic Connectivity" ($statusCode -eq 200) "Status: $statusCode, Response Time: ${responseTime}ms"
        Write-TestResult "Response Time" ($responseTime -lt 5000) "${responseTime}ms" "Response time should be under 5 seconds"
        
        # Check response content
        if ($response.Content) {
            $contentLength = $response.Content.Length
            Write-TestResult "Content Response" $true "Received $contentLength bytes"
            
            # Check for common error indicators
            $content = $response.Content.ToLower()
            $hasError = $content.Contains("error") -or $content.Contains("exception") -or $content.Contains("failed")
            Write-TestResult "Error-Free Response" (-not $hasError) "No obvious errors in response content"
        } else {
            Write-TestResult "Content Response" $false "No content received" "Service may not be responding correctly"
        }
        
        return $true
    } catch {
        Write-TestResult "Basic Connectivity" $false "Connection failed: $($_.Exception.Message)" "Check service URL, network connectivity, and service status"
        return $false
    }
}

# Function to test API endpoints
function Test-APIEndpoints {
    Write-ColorOutput "`n=== Testing API Endpoints ===" -Color "Header"
    
    if (-not $script:ServiceUrl) {
        Write-TestResult "API Testing" $false "No service URL available" "Ensure service is deployed and accessible"
        return $false
    }
    
    $apiEndpoints = @(
        @{ Path = "/"; Name = "Root Endpoint"; Method = "GET" },
        @{ Path = "/api/health"; Name = "Health Check"; Method = "GET" },
        @{ Path = "/api/users"; Name = "Users API"; Method = "GET" },
        @{ Path = "/api/food"; Name = "Food API"; Method = "GET" },
        @{ Path = "/api/emotion"; Name = "Emotion API"; Method = "GET" }
    )
    
    $endpointsPassed = 0
    $totalEndpoints = $apiEndpoints.Count
    
    foreach ($endpoint in $apiEndpoints) {
        try {
            $fullUrl = "$script:ServiceUrl$($endpoint.Path)"
            $response = Invoke-WebRequest -Uri $fullUrl -Method $endpoint.Method -TimeoutSec 10 -UseBasicParsing
            
            $isSuccess = $response.StatusCode -in @(200, 201, 202, 204)
            Write-TestResult "$($endpoint.Name)" $isSuccess "Status: $($response.StatusCode)"
            
            if ($isSuccess) {
                $endpointsPassed++
            }
        } catch {
            Write-TestResult "$($endpoint.Name)" $false "Request failed: $($_.Exception.Message)"
        }
    }
    
    $apiSuccessRate = [math]::Round(($endpointsPassed / $totalEndpoints) * 100, 2)
    Write-TestResult "API Success Rate" ($apiSuccessRate -ge 80) "$endpointsPassed/$totalEndpoints endpoints working ($apiSuccessRate%)"
    
    return $apiSuccessRate -ge 80
}

# Function to test Cloud SQL connectivity
function Test-CloudSQLConnectivity {
    Write-ColorOutput "`n=== Testing Cloud SQL Integration ===" -Color "Header"
    
    try {
        # Check if Cloud SQL instance exists with better error handling
        $sqlInstancesJson = gcloud sql instances list --format="json" 2>$null
        $sqlInstances = $null
        
        if ($sqlInstancesJson) {
            try {
                $sqlInstances = $sqlInstancesJson | ConvertFrom-Json
            } catch {
                Write-ColorOutput "    Warning: Failed to parse Cloud SQL instances JSON, trying fallback method" -Color "Warning"
                # Try text-based fallback
                $sqlInstancesText = gcloud sql instances list 2>$null
                if ($sqlInstancesText -and $sqlInstancesText.Contains("INSTANCE_NAME")) {
                    Write-TestResult "Cloud SQL Instance Exists (Text Parse)" $true "Cloud SQL instances found (text parsing)"
                } else {
                    Write-TestResult "Cloud SQL Instance Exists" $false "No Cloud SQL instances found" "Create and configure Cloud SQL instance"
                }
            }
        } else {
            Write-TestResult "Cloud SQL Instance Exists" $false "No Cloud SQL instances found" "Create and configure Cloud SQL instance"
        }
        
        if ($sqlInstances -and $sqlInstances.Count -gt 0) {
            $instance = $sqlInstances[0]
            $instanceName = if ($instance.name) { $instance.name } else { "Unknown" }
            $instanceState = if ($instance.state) { $instance.state } else { "Unknown" }
            Write-TestResult "Cloud SQL Instance Exists" $true "Instance: $instanceName, State: $instanceState"
            
            # Check database connectivity through API
            if ($script:ServiceUrl) {
                try {
                    $dbTestUrl = "$script:ServiceUrl/api/test/database"
                    $response = Invoke-WebRequest -Uri $dbTestUrl -Method GET -TimeoutSec 15 -UseBasicParsing
                    
                    if ($response.StatusCode -eq 200) {
                        Write-TestResult "Database Connectivity" $true "Application can connect to database"
                        
                        # Parse response for more details with error handling
                        if ($response.Content) {
                            try {
                                $dbResult = $response.Content | ConvertFrom-Json
                                if ($dbResult.connected) {
                                    Write-TestResult "Database Operations" $true "Database operations working"
                                } else {
                                    Write-TestResult "Database Operations" $false "Database operations failed"
                                }
                            } catch {
                                Write-TestResult "Database Operations" $false "Could not parse database test response"
                            }
                        } else {
                            Write-TestResult "Database Operations" $false "Empty response from database test"
                        }
                    } else {
                        Write-TestResult "Database Connectivity" $false "Database test endpoint returned status $($response.StatusCode)"
                    }
                } catch {
                    Write-TestResult "Database Connectivity" $false "Database test failed: $($_.Exception.Message)" "Check database connection string and Cloud SQL configuration"
                }
            }
        }
    } catch {
        Write-TestResult "Cloud SQL Check" $false "Failed to check Cloud SQL: $($_.Exception.Message)" "Verify Cloud SQL API permissions"
    }
}

# Function to check service logs
function Test-ServiceLogs {
    Write-ColorOutput "`n=== Checking Service Logs ===" -Color "Header"
    
    try {
        # Get logs with better error handling
        $logsJson = gcloud logging read "resource.type=cloud_run_revision AND resource.labels.service_name=$ServiceName" --limit=50 --format="json" 2>$null
        $logs = $null
        
        if ($logsJson) {
            try {
                $logs = $logsJson | ConvertFrom-Json
            } catch {
                Write-ColorOutput "    Warning: Failed to parse logs JSON, trying fallback method" -Color "Warning"
                # Try text-based fallback
                $logsText = gcloud logging read "resource.type=cloud_run_revision AND resource.labels.service_name=$ServiceName" --limit=10 --format="text" 2>$null
                if ($logsText) {
                    Write-TestResult "Log Access (Text Parse)" $true "Log entries found (text parsing)"
                    $lineCount = ($logsText -split "`n").Count
                    Write-TestResult "Recent Log Activity (Text Parse)" $true "$lineCount log lines retrieved"
                } else {
                    Write-TestResult "Log Access" $false "Could not retrieve service logs" "Check Cloud Logging API permissions"
                }
                return
            }
        } else {
            Write-TestResult "Log Access" $false "Could not retrieve service logs" "Check Cloud Logging API permissions"
            return
        }
        
        if ($logs -and $logs.Count -gt 0) {
            $recentLogs = $null
            try {
                $recentLogs = $logs | Where-Object {
                    if ($_.timestamp) {
                        try {
                            [DateTime]::Parse($_.timestamp).AddMinutes(-30) -gt (Get-Date)
                        } catch {
                            $false
                        }
                    } else {
                        $false
                    }
                }
            } catch {
                Write-ColorOutput "    Warning: Could not filter logs by timestamp" -Color "Warning"
                $recentLogs = $logs | Select-Object -First 10 # Use first 10 as fallback
            }
            
            if ($recentLogs -and $recentLogs.Count -gt 0) {
                $errorLogs = $null
                $warningLogs = $null
                
                try {
                    $errorLogs = $recentLogs | Where-Object { $_.severity -in ("ERROR", "CRITICAL", "ALERT") }
                    $warningLogs = $recentLogs | Where-Object { $_.severity -eq "WARNING" }
                } catch {
                    Write-ColorOutput "    Warning: Could not categorize logs by severity" -Color "Warning"
                }
                
                $errorCount = if ($errorLogs) { $errorLogs.Count } else { 0 }
                $warningCount = if ($warningLogs) { $warningLogs.Count } else { 0 }
                
                Write-TestResult "Recent Log Activity" $true "$($recentLogs.Count) log entries in last 30 minutes"
                Write-TestResult "Error Logs" ($errorCount -eq 0) "$errorCount error entries found"
                Write-TestResult "Warning Logs" ($warningCount -lt 5) "$warningCount warning entries found"
                
                if ($Detailed -and $errorLogs -and $errorLogs.Count -gt 0) {
                    Write-ColorOutput "    Recent errors:" -Color "Warning"
                    foreach ($error in $errorLogs | Select-Object -First 3) {
                        $timestamp = if ($error.timestamp) { $error.timestamp } else { "Unknown time" }
                        $message = if ($error.textPayload) { $error.textPayload } elseif ($error.jsonPayload) { $error.jsonPayload | ConvertTo-Json -Compress } else { "No message" }
                        Write-ColorOutput "      $timestamp`: $message" -Color "Detail"
                    }
                }
            } else {
                Write-TestResult "Recent Log Activity" $false "No recent log entries found" "Service may not be generating logs or is inactive"
            }
        } else {
            Write-TestResult "Log Access" $false "Could not retrieve service logs" "Check Cloud Logging API permissions"
        }
    } catch {
        Write-TestResult "Log Check" $false "Failed to check logs: $($_.Exception.Message)" "Verify Cloud Logging API permissions"
    }
}

# Function to generate summary report
function New-SummaryReport {
    Write-ColorOutput "`n=== Deployment Verification Summary ===" -Color "Header"
    
    $totalTests = $TestResults.Count
    $passedTests = ($TestResults | Where-Object { $_.Passed }).Count
    $failedTests = $totalTests - $passedTests
    $successRate = if ($totalTests -gt 0) { [math]::Round(($passedTests / $totalTests) * 100, 2) } else { 0 }
    
    Write-ColorOutput "Total Tests: $totalTests" -Color "Detail"
    Write-ColorOutput "Passed: $passedTests" -Color "Success"
    Write-ColorOutput "Failed: $failedTests" -Color "Failure"
    Write-ColorOutput "Success Rate: $successRate%" -Color $(if ($successRate -ge 80) { "Success" } else { "Failure" })
    
    if ($script:ServiceUrl) {
        Write-ColorOutput "`nService URL: $script:ServiceUrl" -Color "Info"
    }
    
    if ($failedTests -gt 0) {
        Write-ColorOutput "`nFailed Tests:" -Color "Warning"
        foreach ($result in $TestResults | Where-Object { -not $_.Passed }) {
            Write-ColorOutput "  - $($result.TestName)" -Color "Failure"
            if ($result.Suggestion) {
                Write-ColorOutput "    Suggestion: $($result.Suggestion)" -Color "Warning"
            }
        }
    }
    
    # Generate JSON report
    $reportPath = "cloudrun-deployment-report-$(Get-Date -Format 'yyyyMMdd_HHmmss').json"
    $report = @{
        Timestamp = Get-Date -Format "yyyy-MM-ddTHH:mm:ssZ"
        ServiceName = $ServiceName
        Region = $Region
        ServiceUrl = $script:ServiceUrl
        OverallSuccess = $script:OverallSuccess
        TotalTests = $totalTests
        PassedTests = $passedTests
        FailedTests = $failedTests
        SuccessRate = $successRate
        TestResults = $TestResults
    }
    
    $report | ConvertTo-Json -Depth 10 | Out-File -FilePath $reportPath
    Write-ColorOutput "`nDetailed report saved to: $reportPath" -Color "Info"
    
    return $script:OverallSuccess
}

# Main execution
function Main {
    Write-ColorOutput "KKT Web Application - Cloud Run Deployment Verification" -Color "Header"
    Write-ColorOutput "======================================================" -Color "Header"
    
    # Check prerequisites
    if (-not $SkipGcloudCheck) {
        if (-not (Test-GcloudSetup)) {
            Write-ColorOutput "`nPrerequisites failed. Use -SkipGcloudCheck to skip these checks." -Color "Warning"
            return $false
        }
    }
    
    # Get service details
    $serviceInfo = Get-CloudRunServiceDetails
    if (-not $serviceInfo) {
        Write-ColorOutput "`nCannot proceed without service information." -Color "Failure"
        return $false
    }
    
    # Run all tests
    Test-ServiceConnectivity
    Test-APIEndpoints
    Test-CloudSQLConnectivity
    Test-ServiceLogs
    
    # Generate summary
    $success = New-SummaryReport
    
    Write-ColorOutput "`n=== Verification Complete ===" -Color $(if ($success) { "Success" } else { "Failure" })
    
    return $success
}

# Execute main function
try {
    $success = Main
    exit $(if ($success) { 0 } else { 1 })
} catch {
    Write-ColorOutput "`nScript execution failed: $($_.Exception.Message)" -Color "Failure"
    Write-ColorOutput "Stack trace: $($_.ScriptStackTrace)" -Color "Detail"
    exit 1
}