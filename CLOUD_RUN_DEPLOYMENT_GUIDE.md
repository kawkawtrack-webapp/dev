# KKT Web Application - Google Cloud Run Deployment Guide

This comprehensive guide walks you through deploying the KKT web application to Google Cloud Run with Cloud SQL integration. Follow these steps from prerequisites to post-deployment verification.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Step-by-Step Deployment Process](#step-by-step-deployment-process)
3. [Post-Deployment Verification](#post-deployment-verification)
4. [Troubleshooting](#troubleshooting)
5. [Maintenance and Updates](#maintenance-and-updates)

---

## 1. Prerequisites

### Google Cloud SDK Installation

#### Windows

1. Download the Google Cloud SDK installer from [https://cloud.google.com/sdk/docs/install](https://cloud.google.com/sdk/docs/install)
2. Run the installer and follow the setup wizard
3. Open a new Command Prompt or PowerShell window after installation

#### macOS

```bash
# Using Homebrew (recommended)
brew install google-cloud-sdk

# Or download and install manually
curl https://sdk.cloud.google.com | bash
exec -l $SHELL
```

#### Linux (Debian/Ubuntu)

```bash
# Add the Cloud SDK distribution URI as a package source
echo "deb [signed-by=/usr/share/keyrings/cloud.google.gpg] https://packages.cloud.google.com/apt cloud-sdk main" | sudo tee -a /etc/apt/sources.list.d/google-cloud-sdk.list

# Import the Google Cloud public key
curl https://packages.cloud.google.com/apt/doc/apt-key.gpg | sudo apt-key --keyring /usr/share/keyrings/cloud.google.gpg add -

# Update and install
sudo apt-get update && sudo apt-get install google-cloud-sdk
```

### Authentication Setup

1. Initialize the gcloud CLI:

```bash
gcloud init
```

2. Follow the prompts to:
   - Log in with your Google account
   - Select or create a Google Cloud project
   - Choose a default region and zone

3. Authenticate for application access:

```bash
gcloud auth login
gcloud auth application-default login
```

4. Verify authentication:

```bash
gcloud auth list
gcloud config list
```

### Required Permissions and Roles

Ensure your account has the following IAM roles for the project:

- **Owner** or **Editor** (for full access during setup)
- **Cloud Run Admin** (`roles/run.admin`)
- **Cloud SQL Admin** (`roles/sql.admin`)
- **Artifact Registry Admin** (`roles/artifactregistry.admin`)
- **Service Account User** (`roles/iam.serviceAccountUser`)
- **Secret Manager Admin** (if using Secret Manager)

To assign roles:

```bash
# Replace USER_EMAIL with your email and PROJECT_ID with your project ID
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="user:USER_EMAIL" \
    --role="ROLE_NAME"
```

---

## 2. Step-by-Step Deployment Process

### Environment Variable Setup

The KKT application requires several environment variables for proper operation. Use the provided scripts to manage these variables.

#### Option 1: Using the Setup Scripts

1. **Create an environment template**:

   ```bash
   # Linux/macOS
   ./setup-env-variables.sh template
   
   # Windows
   setup-env-variables.bat template
   ```

2. **Fill in your values**:
   - Copy `.env.cloudrun` to `.env`
   - Edit `.env` with your actual values
   - Add `.env` to your `.gitignore` file

3. **Validate your setup**:

   ```bash
   # Linux/macOS
   ./setup-env-variables.sh validate
   
   # Windows
   setup-env-variables.bat validate
   ```

#### Option 2: Using Secret Manager (Recommended for Production)

For enhanced security, use Google Cloud Secret Manager:

1. **Create secrets**:

   ```bash
   # Database credentials
   gcloud secrets create db-username --replication-policy=automatic
   echo 'your-db-username' | gcloud secrets versions add db-username --data-file=-
   
   gcloud secrets create db-password --replication-policy=automatic
   echo 'your-db-password' | gcloud secrets versions add db-password --data-file=-
   
   # JWT secret
   gcloud secrets create jwt-secret --replication-policy=automatic
   echo 'your-jwt-secret' | gcloud secrets versions add jwt-secret --data-file=-
   
   # Google OAuth credentials
   gcloud secrets create google-client-id --replication-policy=automatic
   echo 'your-google-client-id' | gcloud secrets versions add google-client-id --data-file=-
   
   gcloud secrets create google-client-secret --replication-policy=automatic
   echo 'your-google-client-secret' | gcloud secrets versions add google-client-secret --data-file=-
   ```

2. **Grant access to your service account**:

   ```bash
   # Get your Cloud Run service account
   PROJECT_NUMBER=$(gcloud projects describe $(gcloud config get-value project) --format='value(projectNumber)')
   SERVICE_ACCOUNT="${PROJECT_NUMBER}-compute@developer.gserviceaccount.com"
   
   # Grant secret access
   for secret in db-username db-password jwt-secret google-client-id google-client-secret; do
       gcloud secrets add-iam-policy-binding $secret \
           --member="serviceAccount:$SERVICE_ACCOUNT" \
           --role="roles/secretmanager.secretAccessor"
   done
   ```

### Google Cloud Services Setup

Use the provided deployment script to set up all required Google Cloud services:

```bash
# Make the script executable (Linux/macOS)
chmod +x setup-cloud-deployment.sh

# Run the deployment script
./setup-cloud-deployment.sh
```

This script will:

1. Verify your gcloud setup and authentication
2. Enable required APIs:
   - Cloud Run API
   - Cloud SQL Admin API
   - VPC Access API
   - Cloud Build API
   - Artifact Registry API
3. Verify your Cloud SQL instance
4. Create an Artifact Registry repository
5. Configure Docker authentication
6. Build and push the Docker image
7. Deploy to Cloud Run with Cloud SQL integration

#### Manual Setup (Alternative)

If you prefer to set up services manually:

1. **Enable required APIs**:

   ```bash
   gcloud services enable run.googleapis.com
   gcloud services enable sqladmin.googleapis.com
   gcloud services enable vpcaccess.googleapis.com
   gcloud services enable cloudbuild.googleapis.com
   gcloud services enable artifactregistry.googleapis.com
   ```

2. **Create Artifact Registry repository**:

   ```bash
   gcloud artifacts repositories create kkt-repo \
       --repository-format=docker \
       --location=us-central1 \
       --description="Docker repository for KKT web application"
   ```

3. **Configure Docker authentication**:

   ```bash
   gcloud auth configure-docker us-central1-docker.pkg.dev
   ```

### Container Build and Deployment Process

#### Building the Docker Image

The [`Dockerfile`](Dockerfile) is optimized for Cloud Run deployment with multi-stage builds:

1. **Build stage**: Installs dependencies and creates a virtual environment
2. **Runtime stage**: Creates a minimal production image with only runtime dependencies

To build manually:

```bash
# Set variables
PROJECT_ID=$(gcloud config get-value project)
REGION="us-central1"
REPO_NAME="kkt-repo"
SERVICE_NAME="kkt-web-app"
TIMESTAMP=$(date +%Y%m%d-%H%M%S)

# Build tags
IMAGE_TAG="$REGION-docker.pkg.dev/$PROJECT_ID/$REPO_NAME/$SERVICE_NAME:$TIMESTAMP"
IMAGE_TAG_LATEST="$REGION-docker.pkg.dev/$PROJECT_ID/$REPO_NAME/$SERVICE_NAME:latest"

# Build the image
docker build -t $IMAGE_TAG -t $IMAGE_TAG_LATEST .
```

#### Pushing to Artifact Registry

```bash
# Push both tags
docker push $IMAGE_TAG
docker push $IMAGE_TAG_LATEST
```

#### Deploying to Cloud Run

Using environment variables:

```bash
gcloud run deploy $SERVICE_NAME \
    --image=$IMAGE_TAG \
    --region=$REGION \
    --platform=managed \
    --allow-unauthenticated \
    --memory=512Mi \
    --cpu=1 \
    --timeout=300 \
    --concurrency=10 \
    --max-instances=10 \
    --set-cloudsql-instances=CLOUD_SQL_CONNECTION_NAME \
    --set-env-vars=DB_TYPE=cloudsql,CLOUD_SQL_CONNECTION_NAME=CLOUD_SQL_CONNECTION_NAME,DB_USER=$DB_USER,DB_PASS=$DB_PASS,DB_NAME=$DB_NAME,DB_SOCKET=$DB_SOCKET,JWT_SECRET_KEY=$JWT_SECRET_KEY,GOOGLE_CLIENT_ID=$GOOGLE_CLIENT_ID,GOOGLE_CLIENT_SECRET=$GOOGLE_CLIENT_SECRET
```

Using Secret Manager:

```bash
gcloud run deploy $SERVICE_NAME \
    --image=$IMAGE_TAG \
    --region=$REGION \
    --platform=managed \
    --allow-unauthenticated \
    --memory=512Mi \
    --cpu=1 \
    --timeout=300 \
    --concurrency=10 \
    --max-instances=10 \
    --set-cloudsql-instances=CLOUD_SQL_CONNECTION_NAME \
    --set-env-vars=DB_TYPE=cloudsql,CLOUD_SQL_CONNECTION_NAME=CLOUD_SQL_CONNECTION_NAME \
    --set-secrets=DB_USER=db-username:latest,DB_PASS=db-password:latest,JWT_SECRET_KEY=jwt-secret:latest,GOOGLE_CLIENT_ID=google-client-id:latest,GOOGLE_CLIENT_SECRET=google-client-secret:latest
```

### Cloud Run Configuration with Cloud SQL Integration

The deployment includes:

- **Cloud SQL Integration**: Direct connection using Unix socket
- **Resource Allocation**: 512Mi memory, 1 vCPU
- **Scaling**: Up to 10 instances, 10 concurrent requests per instance
- **Timeout**: 300 seconds (5 minutes)
- **Health Checks**: Built-in health check endpoint at `/`

The application is configured to use Cloud SQL through the Unix socket at `/cloudsql/PROJECT_ID:REGION:INSTANCE_NAME`.

---

## 3. Post-Deployment Verification

### Verify the Deployment is Working

1. **Get the service URL**:

   ```bash
   SERVICE_URL=$(gcloud run services describe kkt-web-app \
       --region=us-central1 \
       --format="value(status.url)")
   echo "Service URL: $SERVICE_URL"
   ```

2. **Test the application**:

   ```bash
   # Test the main endpoint
   curl -f "$SERVICE_URL/"
   
   # Test the health endpoint
   curl -f "$SERVICE_URL/health"
   ```

3. **Check service status**:

   ```bash
   gcloud run services describe kkt-web-app \
       --region=us-central1 \
       --format="table(status.latestReadyRevisionName, status.url, status.latestReadyRevisionName)"
   ```

### Testing Database Connectivity

1. **Check Cloud SQL instance status**:

   ```bash
   gcloud sql instances describe kktweb-app \
       --format="table(state, databaseVersion, connectionName)"
   ```

2. **Test database connection from the application**:

   ```bash
   # View application logs for database connection status
   gcloud run services logs read kkt-web-app \
       --region=us-central1 \
       --limit=50
   ```

3. **Verify database tables**:

   The application should automatically create required tables on startup. Check the logs for migration messages.

### Checking Application Logs

1. **View recent logs**:

   ```bash
   gcloud run services logs read kkt-web-app \
       --region=us-central1 \
       --limit=100
   ```

2. **Follow logs in real-time**:

   ```bash
   gcloud run services logs tail kkt-web-app \
       --region=us-central1
   ```

3. **Filter logs by severity**:

   ```bash
   # Show only errors
   gcloud run services logs read kkt-web-app \
       --region=us-central1 \
       --filter='severity>=ERROR'
   
   # Show warnings and errors
   gcloud run services logs read kkt-web-app \
       --region=us-central1 \
       --filter='severity>=WARNING'
   ```

### Health Check Verification

The Dockerfile includes a health check that runs every 30 seconds:

```dockerfile
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/ || exit 1
```

To verify health checks:

1. **Check health check status**:

   ```bash
   gcloud run services describe kkt-web-app \
       --region=us-central1 \
       --format="table(status.latestReadyRevisionName, status.conditions)"
   ```

2. **Manual health check**:

   ```bash
   curl -f "$SERVICE_URL/health"
   # Expected response: {"status": "healthy"}
   ```

---

## 4. Troubleshooting

### Common Deployment Issues

#### Build Failures

**Issue**: Docker build fails with dependency errors

**Solution**:
1. Check your `backend/requirements.txt` for correct versions
2. Ensure all dependencies are compatible with Python 3.11
3. Check for any missing system dependencies

```bash
# Debug build issues
docker build --no-cache --progress=plain .
```

#### Deployment Failures

**Issue**: Cloud Run deployment fails

**Solution**:
1. Check if all required APIs are enabled:

   ```bash
   gcloud services list --enabled | grep -E "(run|sql|artifact)"
   ```

2. Verify your service account has required permissions

3. Check if the image was successfully pushed to Artifact Registry:

   ```bash
   gcloud artifacts docker images list \
       us-central1-docker.pkg.dev/$(gcloud config get-value project)/kkt-repo
   ```

#### Service Not Starting

**Issue**: Service starts but crashes immediately

**Solution**:
1. Check the logs for error messages:

   ```bash
   gcloud run services logs read kkt-web-app \
       --region=us-central1 \
       --limit=50
   ```

2. Verify all environment variables are set correctly

3. Check if the Cloud SQL instance is running and accessible

### Database Connection Problems

#### Connection Refused

**Issue**: Application cannot connect to Cloud SQL

**Solution**:
1. Verify the Cloud SQL instance is running:

   ```bash
   gcloud sql instances describe kktweb-app --format="value(state)"
   ```

2. Check the connection name format:

   ```bash
   gcloud sql instances describe kktweb-app --format="value(connectionName)"
   ```

3. Ensure the service account has Cloud SQL Client role:

   ```bash
   PROJECT_NUMBER=$(gcloud projects describe $(gcloud config get-value project) --format='value(projectNumber)')
   SERVICE_ACCOUNT="${PROJECT_NUMBER}-compute@developer.gserviceaccount.com"
   
   gcloud projects add-iam-policy-binding $(gcloud config get-value project) \
       --member="serviceAccount:$SERVICE_ACCOUNT" \
       --role="roles/cloudsql.client"
   ```

#### Authentication Failures

**Issue**: Database authentication fails

**Solution**:
1. Verify database credentials in Secret Manager or environment variables
2. Check if the database user exists and has the correct permissions:

   ```bash
   gcloud sql users list --instance=kktweb-app
   ```

3. Reset the database user password if necessary:

   ```bash
   gcloud sql users set-password postgres \
       --instance=kktweb-app \
       --password=NEW_PASSWORD
   ```

### Environment Variable Issues

#### Variables Not Available

**Issue**: Application cannot access environment variables

**Solution**:
1. List current environment variables:

   ```bash
   gcloud run services describe kkt-web-app \
       --region=us-central1 \
       --format="yaml(spec.template.spec.containers[0].env)"
   ```

2. Update environment variables:

   ```bash
   gcloud run services update kkt-web-app \
       --region=us-central1 \
       --set-env-vars="VAR_NAME=VAR_VALUE"
   ```

3. If using Secret Manager, verify secret access:

   ```bash
   gcloud secrets list --filter="name~db-"
   gcloud secrets versions list db-password
   ```

### Performance Optimization Tips

#### Cold Start Issues

**Issue**: Slow initial response times

**Solution**:
1. Set minimum instances:

   ```bash
   gcloud run services update kkt-web-app \
       --region=us-central1 \
       --min-instances=1
   ```

2. Optimize the Docker image for faster startup:

   - Reduce the number of dependencies
   - Use multi-stage builds
   - Pre-compile Python bytecode

#### Memory Issues

**Issue**: Out of memory errors

**Solution**:
1. Increase memory allocation:

   ```bash
   gcloud run services update kkt-web-app \
       --region=us-central1 \
       --memory=1Gi
   ```

2. Monitor memory usage:

   ```bash
   gcloud run services logs read kkt-web-app \
       --region=us-central1 \
       --filter='jsonPayload.message~"memory"'
   ```

#### Database Performance

**Issue**: Slow database queries

**Solution**:
1. Enable Cloud SQL Insights:

   ```bash
   gcloud sql instances patch kktweb-app \
       --insights-config-queryInsightsEnabled=true
   ```

2. Check query performance in the Google Cloud Console

3. Add database indexes as needed

---

## 5. Maintenance and Updates

### How to Update the Application

#### Code Updates

1. **Make your code changes** in the local repository

2. **Build and deploy a new version**:

   ```bash
   # Using the deployment script (recommended)
   ./setup-cloud-deployment.sh
   
   # Or manually
   TIMESTAMP=$(date +%Y%m%d-%H%M%S)
   IMAGE_TAG="us-central1-docker.pkg.dev/$(gcloud config get-value project)/kkt-repo/kkt-web-app:$TIMESTAMP"
   
   docker build -t $IMAGE_TAG .
   docker push $IMAGE_TAG
   
   gcloud run services update kkt-web-app \
       --region=us-central1 \
       --image=$IMAGE_TAG
   ```

3. **Verify the deployment**:

   ```bash
   gcloud run services describe kkt-web-app \
       --region=us-central1 \
       --format="table(status.latestReadyRevisionName, status.url)"
   ```

#### Rolling Back

If you need to rollback to a previous version:

1. **List previous revisions**:

   ```bash
   gcloud run revisions list \
       --service=kkt-web-app \
       --region=us-central1 \
       --format="table(metadata.name, metadata.creationTimestamp)"
   ```

2. **Rollback to a specific revision**:

   ```bash
   gcloud run services update-traffic kkt-web-app \
       --region=us-central1 \
       --to-revisions=REVISION_NAME=100
   ```

### Database Migration Process

The application uses Alembic for database migrations. When updating the database schema:

1. **Create a new migration** (locally):

   ```bash
   cd backend
   alembic revision --autogenerate -m "Description of changes"
   ```

2. **Test the migration**:

   ```bash
   # Test against a local database first
   alembic upgrade head
   ```

3. **Apply migration to production**:

   The application will automatically apply migrations on startup if they're pending. Alternatively, you can trigger them manually:

   ```bash
   # Create a temporary instance with migration command
   gcloud run jobs create migrate-db \
       --image=$IMAGE_TAG \
       --region=us-central1 \
       --command="alembic upgrade head" \
       --set-env-vars="DB_TYPE=cloudsql,CLOUD_SQL_CONNECTION_NAME=$CLOUD_SQL_CONNECTION_NAME" \
       --set-secrets="DB_USER=db-username:latest,DB_PASS=db-password:latest"
   
   # Run the migration job
   gcloud run jobs execute migrate-db --region=us-central1
   ```

### Monitoring and Logging

#### Setting Up Monitoring

1. **Enable Cloud Monitoring**:

   ```bash
   gcloud services enable monitoring.googleapis.com
   ```

2. **Create alerting policies**:

   ```bash
   # Example: Alert on high error rate
   gcloud alpha monitoring policies create \
       --notification-channels=YOUR_CHANNEL_ID \
       --condition-display-name="High Error Rate" \
       --condition-filter='metric.type="run.googleapis.com/request_count" resource.type="cloud_run_revision" metric.label.response_code_class="5xx"' \
       --condition-aggregations-alignment-period=300s \
       --condition-aggregations-per-series-aligner=ALIGN_RATE \
       --condition-trigger-threshold-value=0.1 \
       --condition-trigger-threshold-comparison=COMPARISON_GT
   ```

3. **View metrics in Cloud Console**:

   - Go to Monitoring > Metrics Explorer
   - Select Cloud Run metrics:
     - Request count
     - Request latency
     - Instance count
     - Memory usage

#### Log Analysis

1. **Create log-based metrics**:

   ```bash
   gcloud logging metrics create error_count \
       --description="Count of error logs" \
       --log-filter='resource.type="cloud_run_revision" resource.labels.service_name="kkt-web-app" severity>=ERROR'
   ```

2. **Export logs to BigQuery** (for long-term analysis):

   ```bash
   gcloud logging sinks create kkt-logs-sink \
       bigquery.googleapis.com/projects/PROJECT_ID/datasets/kkt_logs \
       --log-filter='resource.type="cloud_run_revision"'
   ```

3. **Set up log alerts**:

   ```bash
   gcloud alpha logging alerts create \
       --display-name="High Error Rate Alert" \
       --log-filter='resource.type="cloud_run_revision" severity>=ERROR' \
       --notification-channels=YOUR_CHANNEL_ID \
       --threshold-value=10 \
       --threshold-period=300s
   ```

#### Performance Monitoring

1. **Enable Cloud Trace**:

   ```bash
   gcloud services enable cloudtrace.googleapis.com
   ```

2. **Add tracing to your application** (if not already implemented):

   The application should include OpenTelemetry or Cloud Trace instrumentation for detailed performance analysis.

3. **Set up custom metrics**:

   ```bash
   # Example: Custom metric for business logic
   gcloud monitoring metrics-descriptor create custom.googleapis.com/kkt/user_registrations \
       --metric-kind=GAUGE \
       --value-type=INT64 \
       --display-name="User Registrations"
   ```

### Security Best Practices

1. **Regularly update dependencies**:

   ```bash
   # Check for outdated packages
   pip list --outdated
   
   # Update requirements.txt with latest secure versions
   ```

2. **Rotate secrets regularly**:

   ```bash
   # Create new secret version
   echo 'new-secret-value' | gcloud secrets versions add jwt-secret --data-file=-
   
   # Update application to use new version
   gcloud run services update kkt-web-app \
       --region=us-central1 \
       --set-secrets="JWT_SECRET_KEY=jwt-secret:latest"
   ```

3. **Use VPC Service Controls** for additional security:

   ```bash
   # Create a service perimeter
   gcloud access-context-manager perimeters create \
       --title="KKT Services" \
       --resources=projects/PROJECT_NUMBER \
       --restricted-services=run.googleapis.com,sqladmin.googleapis.com
   ```

4. **Enable Binary Authorization**:

   ```bash
   # Enable Binary Authorization
   gcloud services enable binaryauthorization.googleapis.com
   
   # Create a policy
   gcloud beta binary authorization policies import \
       --policy-file=/path/to/policy.yaml
   ```

---

## Quick Reference Commands

### Common Deployment Commands

```bash
# Deploy new version
./setup-cloud-deployment.sh

# Check service status
gcloud run services describe kkt-web-app --region=us-central1

# View logs
gcloud run services logs tail kkt-web-app --region=us-central1

# Update environment variables
gcloud run services update kkt-web-app \
    --region=us-central1 \
    --set-env-vars="VAR_NAME=VAR_VALUE"

# Scale service
gcloud run services update kkt-web-app \
    --region=us-central1 \
    --min-instances=1 --max-instances=10
```

### Database Commands

```bash
# Check SQL instance status
gcloud sql instances describe kktweb-app

# Connect to database
gcloud sql connect kktweb-app --user=postgres

# Create database backup
gcloud sql backups create --instance=kktweb-app

# List backups
gcloud sql backups list --instance=kktweb-app
```

### Monitoring Commands

```bash
# Check recent errors
gcloud run services logs read kkt-web-app \
    --region=us-central1 \
    --limit=50 \
    --filter='severity>=ERROR'

# Get service metrics
gcloud run services describe kkt-web-app \
    --region=us-central1 \
    --format="table(status.latestReadyRevisionName, status.url, spec.template.spec.containers[0].resources.limits)"
```

---

## Additional Resources

- [Google Cloud Run Documentation](https://cloud.google.com/run/docs)
- [Cloud Run Best Practices](https://cloud.google.com/run/docs/best-practices)
- [Cloud SQL Documentation](https://cloud.google.com/sql/docs)
- [Secret Manager Documentation](https://cloud.google.com/secret-manager/docs)
- [Cloud Monitoring Documentation](https://cloud.google.com/monitoring/docs)

For any issues not covered in this guide, please refer to the official Google Cloud documentation or create an issue in the project repository.