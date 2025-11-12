# Environment Variables Setup for Cloud Run Deployment

This directory contains scripts to help you manage environment variables and credentials for deploying your application to Google Cloud Run.

## Files

- [`setup-env-variables.sh`](setup-env-variables.sh) - Bash script for Linux/macOS
- [`setup-env-variables.bat`](setup-env-variables.bat) - Batch script for Windows
- `.env.cloudrun` - Environment variables template (created by the scripts)

## Required Environment Variables

The following environment variables are required for Cloud Run deployment:

### Database Configuration
- `DB_USER` - Database username for Cloud SQL
- `DB_PASS` - Database password for Cloud SQL
- `DB_NAME` - Database name (typically `postgres`)
- `DB_SOCKET` - Cloud SQL Unix socket path (`/cloudsql/PROJECT_ID:REGION:INSTANCE_NAME`)

### Authentication
- `JWT_SECRET_KEY` - Secret key for JWT token signing

### Google OAuth
- `GOOGLE_CLIENT_ID` - Google OAuth client ID
- `GOOGLE_CLIENT_SECRET` - Google OAuth client secret

## Usage

### Linux/macOS

```bash
# Show setup instructions
./setup-env-variables.sh instructions

# Create environment file template
./setup-env-variables.sh template

# Validate current environment variables
./setup-env-variables.sh validate

# Export variables for deployment
./setup-env-variables.sh export

# Show Secret Manager setup instructions
./setup-env-variables.sh secrets
```

### Windows

```cmd
REM Show setup instructions
setup-env-variables.bat instructions

REM Create environment file template
setup-env-variables.bat template

REM Validate current environment variables
setup-env-variables.bat validate

REM Export variables for deployment
setup-env-variables.bat export

REM Show Secret Manager setup instructions
setup-env-variables.bat secrets
```

## Setup Process

### 1. Create Environment Template

Run the script with the `template` option to create a `.env.cloudrun` file:

```bash
./setup-env-variables.sh template
```

### 2. Fill in Your Values

1. Copy `.env.cloudrun` to `.env`
2. Fill in the actual values for each variable
3. Add `.env` to your `.gitignore` file to avoid committing credentials

### 3. Validate Your Setup

Run the script with the `validate` option to check if all required variables are set:

```bash
./setup-env-variables.sh validate
```

### 4. Export for Deployment

Run the script with the `export` option to create an export script for deployment:

```bash
./setup-env-variables.sh export
```

This creates a script (`cloudrun-env-export.sh` or `cloudrun-env-export.bat`) that you can source to set the environment variables for deployment.

## Using Secret Manager (Recommended for Production)

For production deployments, it's recommended to use Google Cloud Secret Manager instead of environment variables:

1. Run the script with the `secrets` option to see detailed instructions:

```bash
./setup-env-variables.sh secrets
```

2. Create secrets for each sensitive value:

```bash
# Example for database password
gcloud secrets create db-password --replication-policy=automatic
echo 'your-actual-password' | gcloud secrets versions add db-password --data-file=-
```

3. Grant your Cloud Run service account access to the secrets:

```bash
gcloud secrets add-iam-policy-binding db-password \
    --member='serviceAccount:YOUR_SERVICE_ACCOUNT@PROJECT_ID.iam.gserviceaccount.com' \
    --role='roles/secretmanager.secretAccessor'
```

4. Deploy with secrets:

```bash
gcloud run deploy SERVICE_NAME \
    --set-secrets=DB_PASSWORD=db-password:latest
```

## Getting Your Values

### Database Credentials

1. Go to Google Cloud Console > Cloud SQL > Instances
2. Select your instance and go to the "Users" tab
3. Create a new user or reset password for existing user
4. Note the username and password

### DB_SOCKET

Format: `/cloudsql/PROJECT_ID:REGION:INSTANCE_NAME`

Find this information in your Cloud SQL instance details page.

### JWT Secret Key

Generate a secure random string:

**Linux/macOS:**
```bash
openssl rand -base64 32
```

**Windows PowerShell:**
```powershell
[Convert]::ToBase64String((1..32|%{[byte](Get-Random)})[0..31])
```

### Google OAuth Credentials

1. Go to Google Cloud Console > APIs & Services > Credentials
2. Click "Create Credentials" > "OAuth client ID"
3. Select "Web application" as application type
4. Add authorized redirect URIs (including your Cloud Run URL)
5. Note the Client ID and Client Secret

## Security Best Practices

1. **Never commit actual credentials to version control**
2. **Use different credentials for development and production**
3. **Rotate secrets regularly**
4. **Use Secret Manager for production deployments**
5. **Limit access to secrets to only necessary service accounts**
6. **Monitor access to sensitive resources**

## Troubleshooting

### Variables Not Recognized

If you're using the `.env` file, make sure you're loading it properly:

**Linux/macOS:**
```bash
set -a
source .env
set +a
```

**Windows:**
The batch script cannot directly source `.env` files. You'll need to set the variables manually or use a tool like `dotenv`.

### Permission Issues

Make sure the scripts are executable (Linux/macOS):

```bash
chmod +x setup-env-variables.sh
```

### Cloud Run Deployment Issues

1. Verify all required variables are set
2. Check that the DB_SOCKET path is correct
3. Ensure your Cloud SQL instance is running
4. Verify your service account has the necessary permissions