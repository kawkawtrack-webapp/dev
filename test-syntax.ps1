# Simple test script to check PowerShell syntax
Write-Host "Testing PowerShell syntax..."

function Test-Function {
    param([string]$Message)
    Write-Host $Message
}

try {
    Test-Function -Message "This is a test"
    Write-Host "Script executed successfully"
} catch {
    Write-Host "Error: $_"
}