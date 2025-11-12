# KKT Web Application - Cloud Run Deployment Quick Reference

## Prerequisites Checklist

- [ ] Google Cloud SDK installed and authenticated
- [ ] Required IAM roles: Cloud Run Admin, Cloud SQL Admin, Artifact Registry Admin
- [ ] Environment variables configured (.env file or Secret Manager)
- [ ] Cloud SQL instance created and running
- [ ] Docker installed locally

## Essential Deployment Commands

### 1. Quick Deploy (Using Script)
```bash
# Deploy with all configurations
./setup-cloud-deployment.sh
```

### 2. Manual Deploy
```bash
# Set variables
PROJECT_ID=$(gcloud config get-value project)
REGION="us-central1"
SERVICE_NAME="kkt-web-app"
TIMESTAMP=$(date +%Y%m%d-%H%M%S)
IMAGE_TAG="$REGION-docker.pkg.dev/$PROJECT_ID/kkt-repo/$SERVICE_NAME:$TIMESTAMP"

# Build and push
docker build -t $IMAGE_TAG .
docker push $IMAGE_TAG

# Deploy to Cloud Run
gcloud run deploy $SERVICE_NAME \
    --image=$IMAGE_TAG \
    --region=$REGION \
    --platform=managed \
    --allow-unauthenticated \
    --memory=512Mi \
    --cpu=1 \
    --timeout=300 \
    --set-cloudsql-instances=CLOUD_SQL_CONNECTION_NAME \
    --set-env-vars=DB_TYPE=cloudsql,CLOUD_SQL_CONNECTION_NAME=CLOUD_SQL_CONNECTION_NAME,DB_USER=$DB_USER,DB_PASS=$DB_PASS,DB_NAME=$DB_NAME
```

## Verification Commands

### Service Status
```bash
# Get service URL
SERVICE_URL=$(gcloud run services describe kkt-web-app --region=us-central1 --format="value(status.url)")
echo "Service URL: $SERVICE_URL"

# Check service health
curl -f "$SERVICE_URL/"
curl -f "$SERVICE_URL/health"

# Service details
gcloud run services describe kkt-web-app --region=us-central1
```

### Database Connectivity
```bash
# Check Cloud SQL instance
gcloud sql instances describe kktweb-app --format="table(state, databaseVersion, connectionName)"

# View application logs
gcloud run services logs read kkt-web-app --region=us-central1 --limit=50
```

## Common Troubleshooting Commands

### Service Issues
```bash
# View recent errors
gcloud run services logs read kkt-web-app \
    --region=us-central1 \
    --limit=50 \
    --filter='severity>=ERROR'

# Check environment variables
gcloud run services describe kkt-web-app \
    --region=us-central1 \
    --format="yaml(spec.template.spec.containers[0].env)"

# Update environment variables
gcloud run services update kkt-web-app \
    --region=us-central1 \
    --set-env-vars="VAR_NAME=VAR_VALUE"
```

### Database Issues
```bash
# Check SQL instance status
gcloud sql instances describe kktweb-app --format="value(state)"

# Reset database user password
gcloud sql users set-password postgres \
    --instance=kktweb-app \
    --password=NEW_PASSWORD

# Create database backup
gcloud sql backups create --instance=kktweb-app
```

### Performance Issues
```bash
# Scale service
gcloud run services update kkt-web-app \
    --region=us-central1 \
    --min-instances=1 --max-instances=10

# Increase memory
gcloud run services update kkt-web-app \
    --region=us-central1 \
    --memory=1Gi
```

## Quick Fixes

### Service Not Starting
1. Check logs for errors
2. Verify environment variables
3. Ensure Cloud SQL instance is running
4. Check service account permissions

### Database Connection Failed
1. Verify Cloud SQL connection name
2. Check service account has Cloud SQL Client role
3. Confirm database credentials
4. Test with Cloud SQL proxy locally

### Slow Performance
1. Set minimum instances: `--min-instances=1`
2. Increase memory allocation: `--memory=1Gi`
3. Check for memory issues in logs
4. Enable Cloud SQL Insights

## Testing Your Deployment

Use the automated testing script:
```bash
./test-cloudrun-deployment.sh $SERVICE_URL
```

## Rolling Back

Use the rollback script:
```bash
./rollback-deployment.sh
```

## Links to Detailed Documentation

- [Complete Deployment Guide](CLOUD_RUN_DEPLOYMENT_GUIDE.md)
- [Cloud SQL Setup Guide](CLOUD_SQL_SETUP_GUIDE.md)
- [Database Migration Instructions](RUN_WITH_CLOUD_SQL.md)
- [Google Cloud Run Documentation](https://cloud.google.com/run/docs)
- [Cloud SQL Documentation](https://cloud.google.com/sql/docs)