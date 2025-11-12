#!/bin/bash

# Google Cloud Services Enablement Script for KKT Web Application
# This script enables all required GCP services for the KKT web application deployment

set -e  # Exit on any error

# Color definitions for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Configuration
PROJECT_ID="gaia-capstone6-prd"
REQUIRED_SERVICES=(
    "run.googleapis.com"
    "sql-component.googleapis.com"
    "sqladmin.googleapis.com"
    "artifactregistry.googleapis.com"
    "cloudbuild.googleapis.com"
    "vpcaccess.googleapis.com"
)

# Script options
VERBOSE=false
RETRY_COUNT=3
RETRY_DELAY=5

# Function to print colored output
print_status() {
    local color=$1
    local message=$2
    echo -e "${color}[$(date '+%Y-%m-%d %H:%M:%S')] ${message}${NC}"
}

print_header() {
    echo
    print_status "$CYAN" "=================================================="
    print_status "$CYAN" "$1"
    print_status "$CYAN" "=================================================="
    echo
}

print_success() {
    print_status "$GREEN" "✓ $1"
}

print_warning() {
    print_status "$YELLOW" "⚠ $1"
}

print_error() {
    print_status "$RED" "✗ $1"
}

print_info() {
    print_status "$BLUE" "ℹ $1"
}

# Function to display usage
usage() {
    echo "Usage: $0 [OPTIONS]"
    echo
    echo "Options:"
    echo "  -v, --verbose    Enable verbose output"
    echo "  -h, --help       Display this help message"
    echo
    echo "This script enables the following Google Cloud services for project '$PROJECT_ID':"
    for service in "${REQUIRED_SERVICES[@]}"; do
        echo "  - $service"
    done
}

# Function to parse command line arguments
parse_arguments() {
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
                print_error "Unknown option: $1"
                usage
                exit 1
                ;;
        esac
    done
}

# Function to check if gcloud is installed and authenticated
check_prerequisites() {
    print_header "Checking Prerequisites"
    
    # Check if gcloud is installed
    if ! command -v gcloud &> /dev/null; then
        print_error "Google Cloud SDK (gcloud) is not installed or not in PATH"
        print_info "Please install it from: https://cloud.google.com/sdk/docs/install"
        exit 1
    fi
    print_success "Google Cloud SDK is installed"
    
    # Check if user is authenticated
    if ! gcloud auth list --filter=status:ACTIVE --format="value(account)" | grep -q .; then
        print_error "No active Google Cloud authentication found"
        print_info "Please run: gcloud auth login"
        exit 1
    fi
    print_success "Google Cloud authentication is active"
    
    # Check if project exists and is accessible
    if ! gcloud projects describe "$PROJECT_ID" &> /dev/null; then
        print_error "Project '$PROJECT_ID' not found or not accessible"
        print_info "Please check the project ID and your permissions"
        exit 1
    fi
    print_success "Project '$PROJECT_ID' is accessible"
    
    # Set the current project
    gcloud config set project "$PROJECT_ID"
    print_success "Project context set to '$PROJECT_ID'"
}

# Function to check if a service is already enabled
is_service_enabled() {
    local service=$1
    if gcloud services list --enabled --project="$PROJECT_ID" --filter="name:$service" --format="value(name)" | grep -q "$service"; then
        return 0
    else
        return 1
    fi
}

# Function to enable a single service with retry logic
enable_service() {
    local service=$1
    local attempt=1
    
    while [ $attempt -le $RETRY_COUNT ]; do
        if [ "$VERBOSE" = true ]; then
            print_info "Attempt $attempt/$RETRY_COUNT to enable $service"
        fi
        
        if gcloud services enable "$service" --project="$PROJECT_ID" 2>&1; then
            return 0
        else
            if [ $attempt -eq $RETRY_COUNT ]; then
                return 1
            else
                print_warning "Failed to enable $service (attempt $attempt/$RETRY_COUNT). Retrying in $RETRY_DELAY seconds..."
                sleep $RETRY_DELAY
                ((attempt++))
            fi
        fi
    done
}

# Function to enable all required services
enable_services() {
    print_header "Enabling Google Cloud Services"
    
    local enabled_services=()
    local failed_services=()
    local total_services=${#REQUIRED_SERVICES[@]}
    local current_service=0
    
    for service in "${REQUIRED_SERVICES[@]}"; do
        ((current_service++))
        print_info "Processing service $current_service/$total_services: $service"
        
        if is_service_enabled "$service"; then
            print_success "$service is already enabled"
            enabled_services+=("$service (already enabled)")
        else
            print_info "Enabling $service..."
            if enable_service "$service"; then
                print_success "$service enabled successfully"
                enabled_services+=("$service")
            else
                print_error "Failed to enable $service after $RETRY_COUNT attempts"
                failed_services+=("$service")
            fi
        fi
        echo
    done
    
    # Store results for summary
    ENABLED_SERVICES=("${enabled_services[@]}")
    FAILED_SERVICES=("${failed_services[@]}")
}

# Function to verify services are enabled
verify_services() {
    print_header "Verifying Service Enablement"
    
    local verification_passed=true
    
    for service in "${REQUIRED_SERVICES[@]}"; do
        if is_service_enabled "$service"; then
            print_success "$service is enabled"
        else
            print_error "$service is NOT enabled"
            verification_passed=false
        fi
    done
    
    if [ "$verification_passed" = true ]; then
        print_success "All required services are enabled!"
    else
        print_error "Some services are not enabled. Please check the failed services above."
    fi
    
    return $([ "$verification_passed" = true ] && echo 0 || echo 1)
}

# Function to display summary report
display_summary() {
    print_header "Summary Report"
    
    print_info "Project: $PROJECT_ID"
    print_info "Total required services: ${#REQUIRED_SERVICES[@]}"
    print_info "Successfully enabled: ${#ENABLED_SERVICES[@]}"
    print_info "Failed to enable: ${#FAILED_SERVICES[@]}"
    echo
    
    if [ ${#ENABLED_SERVICES[@]} -gt 0 ]; then
        print_status "$GREEN" "Successfully Enabled Services:"
        for service in "${ENABLED_SERVICES[@]}"; do
            echo "  ✓ $service"
        done
        echo
    fi
    
    if [ ${#FAILED_SERVICES[@]} -gt 0 ]; then
        print_status "$RED" "Failed Services:"
        for service in "${FAILED_SERVICES[@]}"; do
            echo "  ✗ $service"
        done
        echo
        print_warning "Please manually enable the failed services or check your permissions"
    fi
    
    if [ ${#FAILED_SERVICES[@]} -eq 0 ]; then
        print_status "$GREEN" "🎉 All services are ready for KKT web application deployment!"
    else
        print_status "$YELLOW" "⚠️  Some services need attention before proceeding with deployment"
    fi
}

# Main execution function
main() {
    print_header "Google Cloud Services Enablement Script"
    print_info "This script will enable all required services for KKT web application deployment"
    print_info "Target project: $PROJECT_ID"
    echo
    
    parse_arguments "$@"
    check_prerequisites
    enable_services
    verify_services
    display_summary
    
    # Exit with appropriate code
    if [ ${#FAILED_SERVICES[@]} -eq 0 ]; then
        exit 0
    else
        exit 1
    fi
}

# Execute main function with all arguments
main "$@"