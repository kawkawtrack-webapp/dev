#!/bin/bash

# Cloud Run Deployment Prerequisites Verification Script
# This script checks if all environment prerequisites are properly set up for Cloud Run deployment

set -e

# Color definitions
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Global variables
VERBOSE=false
FAILED_CHECKS=0
TOTAL_CHECKS=0
SUMMARY_REPORT=""

# Function to print colored output
print_status() {
    local status=$1
    local message=$2
    local details=$3
    
    TOTAL_CHECKS=$((TOTAL_CHECKS + 1))
    
    case $status in
        "PASS")
            echo -e "${GREEN}✓ PASS${NC}: $message"
            if [ "$VERBOSE" = true ] && [ -n "$details" ]; then
                echo -e "   ${CYAN}Details: $details${NC}"
            fi
            SUMMARY_REPORT="${SUMMARY_REPORT}✓ PASS: $message\n"
            ;;
        "FAIL")
            echo -e "${RED}✗ FAIL${NC}: $message"
            if [ -n "$details" ]; then
                echo -e "   ${YELLOW}Suggestion: $details${NC}"
            fi
            SUMMARY_REPORT="${SUMMARY_REPORT}✗ FAIL: $message\n"
            FAILED_CHECKS=$((FAILED_CHECKS + 1))
            ;;
        "WARN")
            echo -e "${YELLOW}⚠ WARN${NC}: $message"
            if [ -n "$details" ]; then
                echo -e "   ${CYAN}Details: $details${NC}"
            fi
            SUMMARY_REPORT="${SUMMARY_REPORT}⚠ WARN: $message\n"
            ;;
        "INFO")
            echo -e "${BLUE}ℹ INFO${NC}: $message"
            if [ -n "$details" ]; then
                echo -e "   ${CYAN}Details: $details${NC}"
            fi
            ;;
    esac
}

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to check Google Cloud SDK
check_gcloud_sdk() {
    echo -e "\n${PURPLE}=== Google Cloud SDK Verification ===${NC}"
    
    # Check if gcloud CLI is installed
    if command_exists gcloud; then
        GCLOUD_VERSION=$(gcloud version --format='value(bundled_python_version)' 2>/dev/null || gcloud version | head -1)
        print_status "PASS" "gcloud CLI is installed" "Version: $GCLOUD_VERSION"
    else
        print_status "FAIL" "gcloud CLI is not installed" "Install Google Cloud SDK from https://cloud.google.com/sdk/docs/install"
        return
    fi
    
    # Check authentication status
    if gcloud auth list --filter=status:ACTIVE --format="value(account)" 2>/dev/null | grep -q .; then
        ACTIVE_ACCOUNT=$(gcloud auth list --filter=status:ACTIVE --format="value(account)" 2>/dev/null)
        print_status "PASS" "gcloud is authenticated" "Active account: $ACTIVE_ACCOUNT"
    else
        print_status "FAIL" "gcloud is not authenticated" "Run 'gcloud auth login' to authenticate"
    fi
    
    # Check if project is configured
    if gcloud config get-value project 2>/dev/null | grep -q .; then
        PROJECT_ID=$(gcloud config get-value project 2>/dev/null)
        print_status "PASS" "Google Cloud project is configured" "Project ID: $PROJECT_ID"
    else
        print_status "FAIL" "No Google Cloud project configured" "Run 'gcloud config set project YOUR_PROJECT_ID'"
    fi
    
    # Check required IAM permissions
    if [ -n "$PROJECT_ID" ]; then
        if gcloud projects get-iam-policy "$PROJECT_ID" --format=json 2>/dev/null | grep -q "roles/run.admin\|roles/run.developer\|roles/cloudbuild.builds.editor\|roles/iam.serviceAccountUser"; then
            print_status "PASS" "Required IAM permissions appear to be configured"
        else
            print_status "WARN" "Some IAM permissions might be missing" "Ensure you have roles/run.admin, roles/run.developer, roles/cloudbuild.builds.editor"
        fi
    fi
}

# Function to check Google Cloud Services
check_gcloud_services() {
    echo -e "\n${PURPLE}=== Google Cloud Services Verification ===${NC}"
    
    if [ -z "$PROJECT_ID" ]; then
        print_status "FAIL" "Cannot check services - no project configured"
        return
    fi
    
    # Check required services
    local required_services=("run.googleapis.com" "sql-component.googleapis.com" "sqladmin.googleapis.com" "artifactregistry.googleapis.com" "cloudbuild.googleapis.com")
    
    for service in "${required_services[@]}"; do
        if gcloud services list --enabled --project="$PROJECT_ID" --filter="config.name:$service" --format="value(config.name)" 2>/dev/null | grep -q "$service"; then
            print_status "PASS" "Service $service is enabled"
        else
            print_status "FAIL" "Service $service is not enabled" "Run 'gcloud services enable $service --project=$PROJECT_ID'"
        fi
    done
    
    # Check Cloud SQL instance
    if gcloud sql instances list --project="$PROJECT_ID" --format="value(name,state)" 2>/dev/null | grep -q .; then
        SQL_INSTANCE=$(gcloud sql instances list --project="$PROJECT_ID" --format="value(name,state)" 2>/dev/null | head -1)
        SQL_NAME=$(echo "$SQL_INSTANCE" | cut -f1)
        SQL_STATE=$(echo "$SQL_INSTANCE" | cut -f2)
        
        if [ "$SQL_STATE" = "RUNNABLE" ]; then
            print_status "PASS" "Cloud SQL instance exists and is running" "Instance: $SQL_NAME"
        else
            print_status "FAIL" "Cloud SQL instance exists but is not running" "Instance: $SQL_NAME, State: $SQL_STATE"
        fi
    else
        print_status "FAIL" "No Cloud SQL instance found" "Create a Cloud SQL instance using 'gcloud sql instances create'"
    fi
    
    # Check Artifact Registry repository
    if gcloud artifacts repositories list --project="$PROJECT_ID" --format="value(name)" 2>/dev/null | grep -q .; then
        REPO_NAME=$(gcloud artifacts repositories list --project="$PROJECT_ID" --format="value(name)" 2>/dev/null | head -1)
        print_status "PASS" "Artifact Registry repository exists" "Repository: $REPO_NAME"
    else
        print_status "FAIL" "No Artifact Registry repository found" "Create one using 'gcloud artifacts repositories create'"
    fi
    
    # Check VPC Access connector (optional)
    if gcloud compute networks vpc-access connectors list --project="$PROJECT_ID" --format="value(name,state)" 2>/dev/null | grep -q .; then
        CONNECTOR_NAME=$(gcloud compute networks vpc-access connectors list --project="$PROJECT_ID" --format="value(name,state)" 2>/dev/null | head -1)
        CONNECTOR_STATE=$(echo "$CONNECTOR_NAME" | cut -f2)
        
        if [ "$CONNECTOR_STATE" = "READY" ]; then
            print_status "PASS" "VPC Access connector exists and is ready"
        else
            print_status "WARN" "VPC Access connector exists but not ready" "State: $CONNECTOR_STATE"
        fi
    else
        print_status "WARN" "No VPC Access connector found" "Required for private Cloud SQL connections"
    fi
}

# Function to check environment variables
check_environment_variables() {
    echo -e "\n${PURPLE}=== Environment Variables Verification ===${NC}"
    
    # Check if .env file exists
    if [ -f ".env" ]; then
        print_status "PASS" ".env file exists"
        
        # Source the .env file safely
        set -a
        source .env 2>/dev/null || true
        set +a
        
        # Check required variables
        local required_vars=("DATABASE_URL" "GOOGLE_CLIENT_ID" "GOOGLE_CLIENT_SECRET" "JWT_SECRET_KEY")
        
        for var in "${required_vars[@]}"; do
            if [ -n "${!var}" ]; then
                print_status "PASS" "Environment variable $var is set"
            else
                print_status "FAIL" "Environment variable $var is not set" "Add $var to your .env file"
            fi
        done
        
        # Validate database credentials format
        if [ -n "$DATABASE_URL" ]; then
            if echo "$DATABASE_URL" | grep -E "^postgres://.+:.+@.+:.+/.+$" > /dev/null; then
                print_status "PASS" "DATABASE_URL format is valid"
            else
                print_status "FAIL" "DATABASE_URL format is invalid" "Expected format: postgres://user:password@host:port/database"
            fi
        fi
        
        # Validate Google OAuth credentials
        if [ -n "$GOOGLE_CLIENT_ID" ] && [ -n "$GOOGLE_CLIENT_SECRET" ]; then
            if echo "$GOOGLE_CLIENT_ID" | grep -E "\.googleusercontent\.com$" > /dev/null; then
                print_status "PASS" "Google OAuth Client ID format is valid"
            else
                print_status "WARN" "Google OAuth Client ID format might be invalid" "Should end with .googleusercontent.com"
            fi
            
            if [ ${#GOOGLE_CLIENT_SECRET} -gt 10 ]; then
                print_status "PASS" "Google OAuth Client Secret appears valid"
            else
                print_status "WARN" "Google OAuth Client Secret might be too short"
            fi
        fi
        
        # Check JWT secret key
        if [ -n "$JWT_SECRET_KEY" ]; then
            if [ ${#JWT_SECRET_KEY} -ge 32 ]; then
                print_status "PASS" "JWT secret key length is sufficient"
            else
                print_status "WARN" "JWT secret key should be at least 32 characters"
            fi
        fi
        
    else
        print_status "FAIL" ".env file does not exist" "Create .env file from .env.example"
    fi
}

# Function to check local environment
check_local_environment() {
    echo -e "\n${PURPLE}=== Local Environment Verification ===${NC}"
    
    # Check Docker
    if command_exists docker; then
        if docker info >/dev/null 2>&1; then
            DOCKER_VERSION=$(docker --version)
            print_status "PASS" "Docker is installed and running" "Version: $DOCKER_VERSION"
        else
            print_status "FAIL" "Docker is installed but not running" "Start Docker daemon"
        fi
    else
        print_status "FAIL" "Docker is not installed" "Install Docker from https://docs.docker.com/get-docker/"
    fi
    
    # Check project structure
    local required_files=("Dockerfile" "backend/main.py" "backend/requirements.txt" "package.json")
    
    for file in "${required_files[@]}"; do
        if [ -f "$file" ]; then
            print_status "PASS" "Required file exists: $file"
        else
            print_status "FAIL" "Required file missing: $file" "Ensure project structure is complete"
        fi
    done
    
    # Check backend dependencies
    if [ -f "backend/requirements.txt" ]; then
        if [ -d "backend/venv" ] || [ -d "backend/.venv" ] || [ -d "venv" ]; then
            print_status "PASS" "Python virtual environment exists"
        else
            print_status "WARN" "No Python virtual environment found" "Create one with 'python -m venv backend/venv'"
        fi
    fi
    
    # Check Node.js dependencies
    if [ -f "package.json" ]; then
        if [ -d "node_modules" ]; then
            print_status "PASS" "Node.js dependencies are installed"
        else
            print_status "WARN" "Node.js dependencies not installed" "Run 'npm install'"
        fi
    fi
}

# Function to check network connectivity
check_network_connectivity() {
    echo -e "\n${PURPLE}=== Network Connectivity Verification ===${NC}"
    
    # Check internet connection
    if ping -c 1 8.8.8.8 >/dev/null 2>&1; then
        print_status "PASS" "Internet connection is available"
    else
        print_status "FAIL" "No internet connection" "Check your network connection"
    fi
    
    # Test Google Cloud API connectivity
    if curl -s --max-time 10 "https://www.googleapis.com/discovery/v1/apis" >/dev/null; then
        print_status "PASS" "Google Cloud API connectivity is working"
    else
        print_status "FAIL" "Cannot connect to Google Cloud APIs" "Check firewall and proxy settings"
    fi
    
    # Check Cloud SQL connectivity (if DATABASE_URL is set)
    if [ -n "$DATABASE_URL" ]; then
        # Extract host from DATABASE_URL
        DB_HOST=$(echo "$DATABASE_URL" | sed -n 's/^postgres:\/\/[^@]*@\([^:]*\):.*$/\1/p')
        
        if [ -n "$DB_HOST" ]; then
            if ping -c 1 "$DB_HOST" >/dev/null 2>&1; then
                print_status "PASS" "Can reach Cloud SQL host: $DB_HOST"
            else
                print_status "WARN" "Cannot ping Cloud SQL host: $DB_HOST" "This might be normal if the instance is private"
            fi
        fi
    fi
}

# Function to display summary
display_summary() {
    echo -e "\n${PURPLE}=== Verification Summary ===${NC}"
    echo -e "Total checks: $TOTAL_CHECKS"
    echo -e "Failed checks: $FAILED_CHECKS"
    echo -e "Passed checks: $((TOTAL_CHECKS - FAILED_CHECKS))"
    
    if [ $FAILED_CHECKS -eq 0 ]; then
        echo -e "\n${GREEN}🎉 All prerequisites are met! You're ready for Cloud Run deployment.${NC}"
        exit_code=0
    else
        echo -e "\n${RED}❌ $FAILED_CHECKS check(s) failed. Please fix the issues before deploying.${NC}"
        exit_code=1
    fi
    
    echo -e "\n${CYAN}Detailed Report:${NC}"
    echo -e "$SUMMARY_REPORT"
    
    exit $exit_code
}

# Function to display usage
usage() {
    echo "Usage: $0 [OPTIONS]"
    echo ""
    echo "Options:"
    echo "  -v, --verbose    Enable verbose output"
    echo "  -h, --help       Display this help message"
    echo ""
    echo "This script verifies all prerequisites for Cloud Run deployment including:"
    echo "  - Google Cloud SDK setup and authentication"
    echo "  - Required Google Cloud services"
    echo "  - Environment variables configuration"
    echo "  - Local environment setup"
    echo "  - Network connectivity"
}

# Main execution
main() {
    echo -e "${CYAN}Cloud Run Deployment Prerequisites Verification${NC}"
    echo -e "${CYAN}================================================${NC}"
    
    # Parse command line arguments
    while [[ $# -gt 0 ]]; do
        case $1 in
            -v|--verbose)
                VERBOSE=true
                shift
                ;;
            -h|--help)
                usage
                exit 0
                ;;
            *)
                echo "Unknown option: $1"
                usage
                exit 1
                ;;
        esac
    done
    
    # Run all checks
    check_gcloud_sdk
    check_gcloud_services
    check_environment_variables
    check_local_environment
    check_network_connectivity
    
    # Display summary
    display_summary
}

# Run main function
main "$@"