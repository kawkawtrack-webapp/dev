#!/bin/bash

# KKT Web Application - Cloud Run Deployment Rollback Script
# This script provides rollback functionality for Cloud Run deployments

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Default values
SERVICE_NAME="kkt-web-app"
REGION="us-central1"
FORCE_ROLLBACK=false
CREATE_BACKUP=true
VERIFY_AFTER_ROLLBACK=true
DB_BACKUP=false

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Function to show usage
show_usage() {
    cat << EOF
Usage: $0 [OPTIONS] [REVISION_NAME]

Rollback the KKT Web Application Cloud Run deployment to a previous version.

ARGUMENTS:
    REVISION_NAME    Optional: Specific revision to rollback to (if not provided, shows available revisions)

OPTIONS:
    -s, --service NAME        Cloud Run service name (default: kkt-web-app)
    -r, --region REGION       Google Cloud region (default: us-central1)
    -f, --force               Skip confirmation prompts
    -b, --no-backup          Skip database backup before rollback
    -d, --db-backup          Create database backup before rollback
    -v, --no-verify          Skip service verification after rollback
    -h, --help               Show this help message

EXAMPLES:
    $0                                    # Show available revisions
    $0 kkt-web-app-00001-abc              # Rollback to specific revision
    $0 -f kkt-web-app-00001-abc           # Force rollback without confirmation
    $0 -d kkt-web-app-00001-abc           # Rollback with database backup
    $0 -s my-service -r us-west1         # Use custom service name and region

EOF
}

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -s|--service)
            SERVICE_NAME="$2"
            shift 2
            ;;
        -r|--region)
            REGION="$2"
            shift 2
            ;;
        -f|--force)
            FORCE_ROLLBACK=true
            shift
            ;;
        -b|--no-backup)
            CREATE_BACKUP=false
            shift
            ;;
        -d|--db-backup)
            DB_BACKUP=true
            shift
            ;;
        -v|--no-verify)
            VERIFY_AFTER_ROLLBACK=false
            shift
            ;;
        -h|--help)
            show_usage
            exit 0
            ;;
        -*)
            print_error "Unknown option: $1"
            show_usage
            exit 1
            ;;
        *)
            if [[ -z "$REVISION_NAME" ]]; then
                REVISION_NAME="$1"
            else
                print_error "Multiple revision names provided"
                show_usage
                exit 1
            fi
            shift
            ;;
    esac
done

# Function to check if gcloud is installed and authenticated
check_gcloud() {
    if ! command -v gcloud &> /dev/null; then
        print_error "gcloud CLI is not installed. Please install it first."
        exit 1
    fi
    
    if ! gcloud auth list --filter=status:ACTIVE --format="value(account)" | head -1 | grep -q "@"; then
        print_error "Not authenticated with gcloud. Please run 'gcloud auth login' first."
        exit 1
    fi
}

# Function to get current service information
get_current_service_info() {
    print_status "Getting current service information..."
    
    if ! SERVICE_INFO=$(gcloud run services describe "$SERVICE_NAME" --region="$REGION" --format="json" 2>/dev/null); then
        print_error "Service '$SERVICE_NAME' not found in region '$REGION'"
        exit 1
    fi
    
    CURRENT_REVISION=$(echo "$SERVICE_INFO" | jq -r '.status.latestReadyRevisionName')
    SERVICE_URL=$(echo "$SERVICE_INFO" | jq -r '.status.url')
    
    print_status "Current revision: $CURRENT_REVISION"
    print_status "Service URL: $SERVICE_URL"
}

# Function to list available revisions
list_revisions() {
    print_status "Fetching available revisions..."
    
    if ! REVISIONS=$(gcloud run revisions list --service="$SERVICE_NAME" --region="$REGION" --format="json" 2>/dev/null); then
        print_error "Failed to fetch revisions for service '$SERVICE_NAME'"
        exit 1
    fi
    
    echo ""
    echo "Available revisions for service '$SERVICE_NAME':"
    echo "=============================================="
    
    # Format and display revisions
    echo "$REVISIONS" | jq -r '.[] | "\(.metadata.name)\t\(.metadata.creationTimestamp)\t\(.status.conditions[]? | select(.type=="Ready") | .status)"' | \
    while IFS=$'\t' read -r name timestamp status; do
        if [[ "$name" == "$CURRENT_REVISION" ]]; then
            echo -e "${GREEN}* $name${NC} (current) - Created: $timestamp - Status: $status"
        else
            echo "  $name - Created: $timestamp - Status: $status"
        fi
    done | sort -k3 -r
    
    echo ""
    echo "Use: $0 <REVISION_NAME> to rollback to a specific revision"
}

# Function to create database backup
create_database_backup() {
    if [[ "$DB_BACKUP" == true ]]; then
        print_status "Creating database backup before rollback..."
        
        # Get Cloud SQL instance name from service configuration
        CLOUD_SQL_INSTANCE=$(gcloud run services describe "$SERVICE_NAME" --region="$REGION" \
            --format="value(spec.template.spec.containers[0].env[?name=='CLOUD_SQL_CONNECTION_NAME'].value)" 2>/dev/null)
        
        if [[ -n "$CLOUD_SQL_INSTANCE" ]]; then
            BACKUP_NAME="pre-rollback-$(date +%Y%m%d-%H%M%S)"
            
            if gcloud sql backups create "$BACKUP_NAME" --instance="$CLOUD_SQL_INSTANCE" --description="Backup before rollback to $REVISION_NAME" 2>/dev/null; then
                print_success "Database backup created: $BACKUP_NAME"
            else
                print_warning "Failed to create database backup. Continuing with rollback..."
            fi
        else
            print_warning "Cloud SQL instance not found. Skipping database backup."
        fi
    fi
}

# Function to verify revision exists
verify_revision_exists() {
    if ! echo "$REVISIONS" | jq -e '.[] | select(.metadata.name=="'$REVISION_NAME'")' > /dev/null 2>&1; then
        print_error "Revision '$REVISION_NAME' not found for service '$SERVICE_NAME'"
        exit 1
    fi
    
    # Check if revision is ready
    REVISION_STATUS=$(echo "$REVISIONS" | jq -r '.[] | select(.metadata.name=="'$REVISION_NAME'") | .status.conditions[]? | select(.type=="Ready") | .status')
    
    if [[ "$REVISION_STATUS" != "True" ]]; then
        print_warning "Revision '$REVISION_NAME' is not in Ready state. Status: $REVISION_STATUS"
        if [[ "$FORCE_ROLLBACK" != true ]]; then
            read -p "Do you want to continue? (y/N): " -n 1 -r
            echo
            if [[ ! $REPLY =~ ^[Yy]$ ]]; then
                print_status "Rollback cancelled."
                exit 0
            fi
        fi
    fi
}

# Function to perform rollback
perform_rollback() {
    print_status "Rolling back to revision: $REVISION_NAME"
    
    # Create backup if requested
    if [[ "$CREATE_BACKUP" == true ]]; then
        create_database_backup
    fi
    
    # Perform the rollback
    if gcloud run services update-traffic "$SERVICE_NAME" \
        --region="$REGION" \
        --to-revisions="$REVISION_NAME=100" 2>/dev/null; then
        print_success "Rollback initiated successfully"
    else
        print_error "Failed to rollback to revision '$REVISION_NAME'"
        exit 1
    fi
    
    # Wait for rollback to complete
    print_status "Waiting for rollback to complete..."
    sleep 10
    
    # Check if rollback was successful
    NEW_CURRENT_REVISION=$(gcloud run services describe "$SERVICE_NAME" --region="$REGION" --format="value(status.latestReadyRevisionName)")
    
    if [[ "$NEW_CURRENT_REVISION" == "$REVISION_NAME" ]]; then
        print_success "Rollback completed successfully"
        print_status "New current revision: $NEW_CURRENT_REVISION"
    else
        print_error "Rollback verification failed. Current revision: $NEW_CURRENT_REVISION"
        exit 1
    fi
}

# Function to verify service after rollback
verify_service() {
    if [[ "$VERIFY_AFTER_ROLLBACK" != true ]]; then
        return 0
    fi
    
    print_status "Verifying service health after rollback..."
    
    # Get updated service URL
    UPDATED_SERVICE_URL=$(gcloud run services describe "$SERVICE_NAME" --region="$REGION" --format="value(status.url)")
    
    # Test basic connectivity
    if curl -f -s --max-time 30 "$UPDATED_SERVICE_URL/" > /dev/null 2>&1; then
        print_success "Service is responding to requests"
    else
        print_warning "Service is not responding properly. Please check the logs."
    fi
    
    # Test health endpoint
    if curl -f -s --max-time 30 "$UPDATED_SERVICE_URL/health" > /dev/null 2>&1; then
        print_success "Health check endpoint is working"
    else
        print_warning "Health check endpoint is not responding. Please check the logs."
    fi
    
    # Show recent logs
    print_status "Recent service logs:"
    gcloud run services logs read "$SERVICE_NAME" --region="$REGION" --limit=10 2>/dev/null || true
}

# Function to show rollback summary
show_summary() {
    echo ""
    echo "=== Rollback Summary ==="
    echo "Service: $SERVICE_NAME"
    echo "Region: $REGION"
    echo "Previous revision: $CURRENT_REVISION"
    echo "New revision: $REVISION_NAME"
    echo "Service URL: $SERVICE_URL"
    echo "Timestamp: $(date)"
    echo ""
    
    if [[ "$DB_BACKUP" == true && -n "$BACKUP_NAME" ]]; then
        echo "Database backup created: $BACKUP_NAME"
    fi
}

# Main execution
main() {
    print_status "KKT Web Application - Cloud Run Rollback Script"
    echo ""
    
    # Check prerequisites
    check_gcloud
    
    # Get current service information
    get_current_service_info
    
    # If no revision specified, just list available revisions
    if [[ -z "$REVISION_NAME" ]]; then
        list_revisions
        exit 0
    fi
    
    # Get available revisions for verification
    REVISIONS=$(gcloud run revisions list --service="$SERVICE_NAME" --region="$REGION" --format="json" 2>/dev/null)
    
    # Verify the revision exists
    verify_revision_exists
    
    # Confirm rollback unless forced
    if [[ "$FORCE_ROLLBACK" != true ]]; then
        echo ""
        print_warning "You are about to rollback service '$SERVICE_NAME' from revision '$CURRENT_REVISION' to '$REVISION_NAME'"
        read -p "Do you want to continue? (y/N): " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            print_status "Rollback cancelled."
            exit 0
        fi
    fi
    
    # Perform the rollback
    perform_rollback
    
    # Verify service after rollback
    verify_service
    
    # Show summary
    show_summary
    
    print_success "Rollback process completed!"
}

# Run main function
main "$@"