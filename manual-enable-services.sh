#!/bin/bash

# Manual Google Cloud Services Enablement Script
# This script directly enables required GCP services for the KKT project

PROJECT_ID="gaia-capstone6-prd"
REGION="us-central1"
REPO_NAME="kkt-repo"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print timestamped messages
print_message() {
    local color=$1
    local message=$2
    echo -e "${color}[$(date '+%Y-%m-%d %H:%M:%S')] ${message}${NC}"
}

# Function to enable a service
enable_service() {
    local service=$1
    print_message $BLUE "Enabling service: $service"
    
    if gcloud services enable "$service" --project="$PROJECT_ID"; then
        print_message $GREEN "✓ Successfully enabled: $service"
        return 0
    else
        print_message $RED "✗ Failed to enable: $service"
        return 1
    fi
}

# Function to create artifact registry repository
create_artifact_repo() {
    print_message $BLUE "Creating Artifact Registry repository: $REPO_NAME"
    
    if gcloud artifacts repositories create "$REPO_NAME" \
        --repository-format=docker \
        --location="$REGION" \
        --project="$PROJECT_ID"; then
        print_message $GREEN "✓ Successfully created repository: $REPO_NAME"
        return 0
    else
        print_message $RED "✗ Failed to create repository: $REPO_NAME"
        return 1
    fi
}

# Function to verify service status
verify_service() {
    local service=$1
    local status=$(gcloud services list --enabled --project="$PROJECT_ID" --filter="name:$service" --format="value(name)")
    
    if [[ -n "$status" ]]; then
        print_message $GREEN "✓ $service is ENABLED"
        return 0
    else
        print_message $RED "✗ $service is NOT ENABLED"
        return 1
    fi
}

# Main execution
print_message $YELLOW "Starting Google Cloud Services Enablement"
print_message $YELLOW "Project ID: $PROJECT_ID"
print_message $YELLOW "Region: $REGION"
echo

# List of services to enable
services=(
    "run.googleapis.com"
    "sql-component.googleapis.com"
    "sqladmin.googleapis.com"
    "artifactregistry.googleapis.com"
    "cloudbuild.googleapis.com"
    "vpcaccess.googleapis.com"
)

# Enable each service
print_message $BLUE "=== Enabling Services ==="
failed_services=()

for service in "${services[@]}"; do
    if ! enable_service "$service"; then
        failed_services+=("$service")
    fi
    echo
done

# Create Artifact Registry repository
print_message $BLUE "=== Creating Artifact Registry Repository ==="
if ! create_artifact_repo; then
    failed_services+=("artifact-registry-repo")
fi
echo

# Verification
print_message $BLUE "=== Verifying Service Status ==="
for service in "${services[@]}"; do
    verify_service "$service"
done

# Verify artifact registry repository
print_message $BLUE "Verifying Artifact Registry repository..."
if gcloud artifacts repositories describe "$REPO_NAME" \
    --location="$REGION" \
    --project="$PROJECT_ID" >/dev/null 2>&1; then
    print_message $GREEN "✓ Artifact Registry repository '$REPO_NAME' exists"
else
    print_message $RED "✗ Artifact Registry repository '$REPO_NAME' does not exist"
fi

echo

# Summary
print_message $YELLOW "=== Summary ==="
if [ ${#failed_services[@]} -eq 0 ]; then
    print_message $GREEN "All services and repositories were successfully enabled/created!"
else
    print_message $RED "The following services/repositories failed:"
    for failed in "${failed_services[@]}"; do
        print_message $RED "  - $failed"
    done
    echo
    print_message $YELLOW "Troubleshooting suggestions:"
    print_message $YELLOW "1. Ensure you have the necessary permissions:"
    print_message $YELLOW "   - Service Usage Admin"
    print_message $YELLOW "   - Artifact Registry Admin"
    print_message $YELLOW "   - Cloud Build Admin"
    print_message $YELLOW "2. Check if billing is enabled for the project"
    print_message $YELLOW "3. Verify your gcloud authentication: gcloud auth list"
    print_message $YELLOW "4. Set the correct project: gcloud config set project $PROJECT_ID"
fi

print_message $GREEN "Script completed at $(date '+%Y-%m-%d %H:%M:%S')"