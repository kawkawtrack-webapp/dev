#!/bin/bash

# setup-env-variables.sh
# Script to manage environment variables for Cloud Run deployment
# This script helps set up and validate all required environment variables

set -e  # Exit on any error

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_header() {
    echo -e "${BLUE}================================${NC}"
    echo -e "${BLUE}$1${NC}"
    echo -e "${BLUE}================================${NC}"
}

# Function to check if a variable is set
check_variable() {
    local var_name=$1
    local var_value=${!var_name}
    
    if [ -z "$var_value" ]; then
        print_error "$var_name is not set"
        return 1
    else
        print_status "$var_name is set"
        return 0
    fi
}

# Function to validate all required variables
validate_variables() {
    print_header "Validating Environment Variables"
    
    local errors=0
    
    # Required variables for Cloud Run deployment
    local required_vars=(
        "DB_USER"
        "DB_PASS"
        "DB_NAME"
        "DB_SOCKET"
        "JWT_SECRET_KEY"
        "GOOGLE_CLIENT_ID"
        "GOOGLE_CLIENT_SECRET"
    )
    
    for var in "${required_vars[@]}"; do
        if ! check_variable "$var"; then
            errors=$((errors + 1))
        fi
    done
    
    if [ $errors -eq 0 ]; then
        print_status "All required environment variables are set!"
        return 0
    else
        print_error "$errors required environment variables are missing"
        return 1
    fi
}

# Function to display setup instructions
show_instructions() {
    print_header "Environment Variables Setup Instructions"
    
    echo -e "${BLUE}1. Database Credentials (Cloud SQL)${NC}"
    echo "   To set up database credentials:"
    echo "   a. Go to Google Cloud Console > Cloud SQL > Instances"
    echo "   b. Select your instance and go to 'Users' tab"
    echo "   c. Create a new user or reset password for existing user"
    echo "   d. Note the username and password for DB_USER and DB_PASS"
    echo "   e. Your database name is typically 'postgres' unless you created a different one"
    echo ""
    
    echo -e "${BLUE}2. DB_SOCKET (Cloud SQL Unix Socket Path)${NC}"
    echo "   Format: /cloudsql/PROJECT_ID:REGION:INSTANCE_NAME"
    echo "   Example: /cloudsql/my-project-123:us-central1:my-instance"
    echo "   Find this in your Cloud SQL instance details page"
    echo ""
    
    echo -e "${BLUE}3. JWT_SECRET_KEY${NC}"
    echo "   Generate a secure random string:"
    echo "   - Linux/Mac: openssl rand -base64 32"
    echo "   - Windows: powershell -Command \"[Convert]::ToBase64String((1..32|%{[byte](Get-Random)})[0..31])\""
    echo ""
    
    echo -e "${BLUE}4. Google OAuth Credentials${NC}"
    echo "   a. Go to Google Cloud Console > APIs & Services > Credentials"
    echo "   b. Click 'Create Credentials' > 'OAuth client ID'"
    echo "   c. Select 'Web application' as application type"
    echo "   d. Add authorized redirect URIs (including your Cloud Run URL)"
    echo "   e. Note the Client ID and Client Secret"
    echo ""
    
    echo -e "${BLUE}5. Using Secret Manager (Recommended for Production)${NC}"
    echo "   Instead of environment variables, you can use Secret Manager:"
    echo "   a. Create secrets: gcloud secrets create SECRET_NAME --replication-policy=automatic"
    echo "   b. Add secret values: echo 'your-value' | gcloud secrets versions add SECRET_NAME --data-file=-"
    echo "   c. Grant access: gcloud secrets add-iam-policy-binding SECRET_NAME --member='serviceAccount:YOUR_SERVICE_ACCOUNT' --role='roles/secretmanager.secretAccessor'"
    echo ""
}

# Function to create environment file template
create_env_template() {
    print_header "Creating Environment File Template"
    
    local env_file=".env.cloudrun"
    
    cat > "$env_file" << EOF
# Cloud Run Environment Variables Template
# Copy this file to .env and fill in your actual values
# DO NOT commit this file with real credentials to version control

# Database Configuration
DB_USER=your_database_username
DB_PASS=your_database_password
DB_NAME=postgres
DB_SOCKET=/cloudsql/PROJECT_ID:REGION:INSTANCE_NAME

# Authentication
JWT_SECRET_KEY=your_jwt_secret_key_here

# Google OAuth
GOOGLE_CLIENT_ID=your_google_client_id_here
GOOGLE_CLIENT_SECRET=your_google_client_secret_here

# Optional: Additional Configuration
CLOUD_RUN_URL=your_cloud_run_url_here
EOF
    
    print_status "Environment template created: $env_file"
    print_warning "Remember to:"
    echo "  1. Copy this to .env and fill in actual values"
    echo "  2. Add .env to your .gitignore file"
    echo "  3. Never commit actual credentials to version control"
}

# Function to export variables for deployment
export_variables() {
    print_header "Exporting Environment Variables for Deployment"
    
    if [ -f ".env" ]; then
        print_status "Loading variables from .env file"
        set -a
        source .env
        set +a
    else
        print_warning ".env file not found. Make sure variables are set in your environment."
    fi
    
    if validate_variables; then
        print_status "Exporting variables for Cloud Run deployment..."
        
        # Create a temporary file with exported variables
        local export_file="cloudrun-env-export.sh"
        
        cat > "$export_file" << EOF
#!/bin/bash
# Exported environment variables for Cloud Run deployment
# Generated on $(date)

export DB_USER="$DB_USER"
export DB_PASS="$DB_PASS"
export DB_NAME="$DB_NAME"
export DB_SOCKET="$DB_SOCKET"
export JWT_SECRET_KEY="$JWT_SECRET_KEY"
export GOOGLE_CLIENT_ID="$GOOGLE_CLIENT_ID"
export GOOGLE_CLIENT_SECRET="$GOOGLE_CLIENT_SECRET"

echo "Environment variables exported successfully!"
EOF
        
        chmod +x "$export_file"
        print_status "Export file created: $export_file"
        print_status "Run 'source $export_file' to export variables in your current shell"
    else
        print_error "Cannot export variables. Please set all required variables first."
        return 1
    fi
}

# Function to show Secret Manager setup
show_secret_manager_setup() {
    print_header "Secret Manager Setup Instructions"
    
    echo -e "${BLUE}Creating Secrets with Secret Manager:${NC}"
    echo ""
    
    echo "# Database Credentials"
    echo "gcloud secrets create db-username --replication-policy=automatic"
    echo "echo '$DB_USER' | gcloud secrets versions add db-username --data-file=-"
    echo ""
    echo "gcloud secrets create db-password --replication-policy=automatic"
    echo "echo '$DB_PASS' | gcloud secrets versions add db-password --data-file=-"
    echo ""
    
    echo "# JWT Secret"
    echo "gcloud secrets create jwt-secret --replication-policy=automatic"
    echo "echo '$JWT_SECRET_KEY' | gcloud secrets versions add jwt-secret --data-file=-"
    echo ""
    
    echo "# Google OAuth Credentials"
    echo "gcloud secrets create google-client-id --replication-policy=automatic"
    echo "echo '$GOOGLE_CLIENT_ID' | gcloud secrets versions add google-client-id --data-file=-"
    echo ""
    echo "gcloud secrets create google-client-secret --replication-policy=automatic"
    echo "echo '$GOOGLE_CLIENT_SECRET' | gcloud secrets versions add google-client-secret --data-file=-"
    echo ""
    
    echo -e "${BLUE}Granting Access to Service Account:${NC}"
    echo "gcloud secrets add-iam-policy-binding db-username --member='serviceAccount:YOUR_SERVICE_ACCOUNT@PROJECT_ID.iam.gserviceaccount.com' --role='roles/secretmanager.secretAccessor'"
    echo "gcloud secrets add-iam-policy-binding db-password --member='serviceAccount:YOUR_SERVICE_ACCOUNT@PROJECT_ID.iam.gserviceaccount.com' --role='roles/secretmanager.secretAccessor'"
    echo "gcloud secrets add-iam-policy-binding jwt-secret --member='serviceAccount:YOUR_SERVICE_ACCOUNT@PROJECT_ID.iam.gserviceaccount.com' --role='roles/secretmanager.secretAccessor'"
    echo "gcloud secrets add-iam-policy-binding google-client-id --member='serviceAccount:YOUR_SERVICE_ACCOUNT@PROJECT_ID.iam.gserviceaccount.com' --role='roles/secretmanager.secretAccessor'"
    echo "gcloud secrets add-iam-policy-binding google-client-secret --member='serviceAccount:YOUR_SERVICE_ACCOUNT@PROJECT_ID.iam.gserviceaccount.com' --role='roles/secretmanager.secretAccessor'"
    echo ""
    
    echo -e "${BLUE}Deploying with Secrets:${NC}"
    echo "gcloud run deploy SERVICE_NAME --set-secrets=DB_USERNAME=db-username:latest,DB_PASSWORD=db-password:latest,JWT_SECRET=jwt-secret:latest,GOOGLE_CLIENT_ID=google-client-id:latest,GOOGLE_CLIENT_SECRET=google-client-secret:latest"
}

# Function to display help
show_help() {
    echo "Usage: $0 [OPTION]"
    echo ""
    echo "Options:"
    echo "  instructions    Show detailed setup instructions"
    echo "  template        Create environment file template"
    echo "  validate        Validate current environment variables"
    echo "  export          Export variables for deployment"
    echo "  secrets         Show Secret Manager setup instructions"
    echo "  help            Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 instructions  # Show setup instructions"
    echo "  $0 template      # Create .env template"
    echo "  $0 validate      # Check if all variables are set"
    echo "  $0 export        # Export variables for deployment"
}

# Main script logic
case "${1:-help}" in
    "instructions")
        show_instructions
        ;;
    "template")
        create_env_template
        ;;
    "validate")
        validate_variables
        ;;
    "export")
        export_variables
        ;;
    "secrets")
        show_secret_manager_setup
        ;;
    "help"|*)
        show_help
        ;;
esac