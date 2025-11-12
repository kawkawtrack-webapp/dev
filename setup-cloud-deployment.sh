#!/bin/bash

# KKT Web Application - Google Cloud Deployment Setup Script
# This script sets up required Google Cloud services and deploys the application to Cloud Run

set -e  # Exit on any error

# Configuration
PROJECT_ID="gaia-capstone6-prd"
REGION="us-central1"
SQL_INSTANCE_NAME="kktweb-app"
REPO_NAME="kkt-repo"
SERVICE_NAME="kkt-web-app"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Logging functions
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Function to check if gcloud is installed and authenticated
check_gcloud_setup() {
    log_info "Checking Google Cloud SDK setup..."
    
    if ! command -v gcloud &> /dev/null; then
        log_error "Google Cloud SDK (gcloud) is not installed. Please install it first."
        exit 1
    fi
    
    # Check if user is authenticated
    if ! gcloud auth list --filter=status:ACTIVE --format="value(account)" | grep -q "@"; then
        log_error "No active Google Cloud account found. Please run 'gcloud auth login' first."
        exit 1
    fi
    
    # Set the project
    gcloud config set project $PROJECT_ID
    log_success "Google Cloud SDK setup verified"
}

# Function to enable required APIs
enable_apis() {
    log_info "Enabling required Google Cloud APIs..."
    
    apis=(
        "run.googleapis.com"
        "sqladmin.googleapis.com"
        "vpcaccess.googleapis.com"
        "cloudbuild.googleapis.com"
        "artifactregistry.googleapis.com"
    )
    
    for api in "${apis[@]}"; do
        log_info "Enabling $api..."
        if gcloud services enable $api --project=$PROJECT_ID; then
            log_success "$api enabled successfully"
        else
            log_error "Failed to enable $api"
            exit 1
        fi
    done
    
    log_success "All required APIs enabled"
}

# Function to verify Cloud SQL instance
verify_cloud_sql() {
    log_info "Verifying Cloud SQL instance '$SQL_INSTANCE_NAME'..."
    
    # Check if instance exists
    if ! gcloud sql instances describe $SQL_INSTANCE_NAME --project=$PROJECT_ID &>/dev/null; then
        log_error "Cloud SQL instance '$SQL_INSTANCE_NAME' not found in project '$PROJECT_ID'"
        log_info "Please create the instance first or check the instance name"
        exit 1
    fi
    
    # Get instance details
    log_info "Retrieving Cloud SQL instance details..."
    SQL_DETAILS=$(gcloud sql instances describe $SQL_INSTANCE_NAME --project=$PROJECT_ID --format="json")
    
    # Extract connection information
    CONNECTION_NAME=$(echo $SQL_DETAILS | jq -r '.connectionName')
    DATABASE_VERSION=$(echo $SQL_DETAILS | jq -r '.databaseVersion')
    REGION_SQL=$(echo $SQL_DETAILS | jq -r '.region')
    IP_ADDRESSES=$(echo $SQL_DETAILS | jq -r '.ipAddresses[].ipAddress' | tr '\n' ', ' | sed 's/,$//')
    
    log_success "Cloud SQL instance verified:"
    echo "  - Connection Name: $CONNECTION_NAME"
    echo "  - Database Version: $DATABASE_VERSION"
    echo "  - Region: $REGION_SQL"
    echo "  - IP Addresses: $IP_ADDRESSES"
    
    # Export for later use
    export CLOUD_SQL_CONNECTION_NAME=$CONNECTION_NAME
}

# Function to create Artifact Registry repository
create_artifact_registry() {
    log_info "Creating Artifact Registry repository '$REPO_NAME'..."
    
    # Check if repository already exists
    if gcloud artifacts repositories describe $REPO_NAME --location=$REGION --project=$PROJECT_ID &>/dev/null; then
        log_warning "Artifact Registry repository '$REPO_NAME' already exists"
    else
        # Create the repository
        if gcloud artifacts repositories create $REPO_NAME \
            --repository-format=docker \
            --location=$REGION \
            --description="Docker repository for KKT web application" \
            --project=$PROJECT_ID; then
            log_success "Artifact Registry repository created successfully"
        else
            log_error "Failed to create Artifact Registry repository"
            exit 1
        fi
    fi
    
    # Get repository path for Docker
    REPO_PATH="$REGION-docker.pkg.dev/$PROJECT_ID/$REPO_NAME"
    log_info "Repository path: $REPO_PATH"
    export ARTIFACT_REPO_PATH=$REPO_PATH
}

# Function to configure Docker authentication
configure_docker_auth() {
    log_info "Configuring Docker authentication for Artifact Registry..."
    
    if gcloud auth configure-docker $REGION-docker.pkg.dev --quiet; then
        log_success "Docker authentication configured"
    else
        log_error "Failed to configure Docker authentication"
        exit 1
    fi
}

# Function to build and push Docker image
build_and_push_image() {
    log_info "Building Docker image..."
    
    # Get current timestamp for image versioning
    TIMESTAMP=$(date +%Y%m%d-%H%M%S)
    IMAGE_TAG="$ARTIFACT_REPO_PATH/$SERVICE_NAME:$TIMESTAMP"
    IMAGE_TAG_LATEST="$ARTIFACT_REPO_PATH/$SERVICE_NAME:latest"
    
    log_info "Building image with tag: $IMAGE_TAG"
    
    # Build the Docker image
    if docker build -t $IMAGE_TAG -t $IMAGE_TAG_LATEST .; then
        log_success "Docker image built successfully"
    else
        log_error "Failed to build Docker image"
        exit 1
    fi
    
    # Push the image
    log_info "Pushing Docker image to Artifact Registry..."
    if docker push $IMAGE_TAG && docker push $IMAGE_TAG_LATEST; then
        log_success "Docker image pushed successfully"
        export DEPLOYED_IMAGE=$IMAGE_TAG
    else
        log_error "Failed to push Docker image"
        exit 1
    fi
}

# Function to deploy to Cloud Run
deploy_to_cloud_run() {
    log_info "Deploying to Cloud Run..."
    
    # Check if Cloud SQL connector is enabled
    if ! gcloud services list --enabled --project=$PROJECT_ID | grep -q "sqladmin.googleapis.com"; then
        log_error "Cloud SQL Admin API is not enabled"
        exit 1
    fi
    
    # Deploy to Cloud Run with Cloud SQL integration
    log_info "Deploying service '$SERVICE_NAME' to Cloud Run..."
    
    if gcloud run deploy $SERVICE_NAME \
        --image=$DEPLOYED_IMAGE \
        --region=$REGION \
        --project=$PROJECT_ID \
        --platform=managed \
        --allow-unauthenticated \
        --memory=512Mi \
        --cpu=1 \
        --timeout=300 \
        --concurrency=10 \
        --max-instances=10 \
        --set-cloudsql-instances=$CLOUD_SQL_CONNECTION_NAME \
        --set-env-vars=DB_TYPE=cloudsql,CLOUD_SQL_CONNECTION_NAME=$CLOUD_SQL_CONNECTION_NAME \
        --quiet; then
        log_success "Application deployed to Cloud Run successfully"
    else
        log_error "Failed to deploy to Cloud Run"
        exit 1
    fi
    
    # Get the service URL
    SERVICE_URL=$(gcloud run services describe $SERVICE_NAME \
        --region=$REGION \
        --project=$PROJECT_ID \
        --format="value(status.url)")
    
    log_success "Deployment completed!"
    echo "=================================="
    echo "Service Name: $SERVICE_NAME"
    echo "Service URL: $SERVICE_URL"
    echo "Region: $REGION"
    echo "Image: $DEPLOYED_IMAGE"
    echo "Cloud SQL Instance: $CLOUD_SQL_CONNECTION_NAME"
    echo "=================================="
}

# Function to verify deployment
verify_deployment() {
    log_info "Verifying deployment..."
    
    # Check service status
    SERVICE_STATUS=$(gcloud run services describe $SERVICE_NAME \
        --region=$REGION \
        --project=$PROJECT_ID \
        --format="value(status.latestReadyRevisionName)")
    
    if [ -n "$SERVICE_STATUS" ]; then
        log_success "Service is ready with revision: $SERVICE_STATUS"
    else
        log_warning "Service might not be fully ready yet"
    fi
    
    # Test health endpoint
    log_info "Testing health endpoint..."
    if curl -f "$SERVICE_URL/health" &>/dev/null || curl -f "$SERVICE_URL/" &>/dev/null; then
        log_success "Health check passed"
    else
        log_warning "Health check failed - service might still be starting up"
    fi
}

# Main execution function
main() {
    log_info "Starting KKT Web Application Cloud Deployment Setup"
    echo "Project: $PROJECT_ID"
    echo "Region: $REGION"
    echo "=================================="
    
    # Execute all steps
    check_gcloud_setup
    enable_apis
    verify_cloud_sql
    create_artifact_registry
    configure_docker_auth
    build_and_push_image
    deploy_to_cloud_run
    verify_deployment
    
    log_success "Cloud deployment setup completed successfully!"
}

# Handle script interruption
trap 'log_error "Script interrupted"; exit 1' INT

# Run main function
main "$@"