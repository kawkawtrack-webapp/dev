# Cloud SQL Proxy Setup Guide for Windows

This guide will help you set up the Cloud SQL Proxy on Windows to connect to your Google Cloud SQL instance reliably, avoiding timeout issues with direct IP connections.

## Overview

The Cloud SQL Proxy provides a secure and reliable way to connect to your Cloud SQL instance without having to whitelist IP addresses or manage SSL certificates. It's the recommended method by Google for connecting to Cloud SQL from applications.

## Prerequisites

- Google Cloud SDK installed (or access to Google Cloud Console)
- Authentication credentials for Google Cloud
- Your Cloud SQL instance connection name: `gaia-capstone6-prd:us-central1:kktweb-app`

## Step 1: Download Cloud SQL Proxy

1. Go to the [Cloud SQL Proxy GitHub releases page](https://github.com/GoogleCloudPlatform/cloud-sql-proxy/releases)
2. Download the latest Windows binary (usually named `cloud-sql-proxy.x64.exe` or similar)
3. Save the file to a convenient location, for example: `C:\cloud-sql-proxy\cloud-sql-proxy.exe`
4. Rename the file to `cloud-sql-proxy.exe` for easier use

## Step 2: Set Up Authentication

### Option A: Using Application Default Credentials (Recommended)

1. Install Google Cloud SDK if not already installed
2. Open Command Prompt or PowerShell
3. Run the following command to authenticate:
   ```
   gcloud auth application-default login
   ```
4. Follow the browser prompt to sign in to your Google account
5. Grant the necessary permissions for Cloud SQL access

### Option B: Using Service Account Key

1. Go to Google Cloud Console → IAM & Admin → Service Accounts
2. Create a new service account or use an existing one
3. Grant the service account the "Cloud SQL Client" role
4. Create and download a JSON key file
5. Save the key file securely (e.g., `C:\cloud-sql-proxy\credentials.json`)

## Step 3: Start the Cloud SQL Proxy

### Method 1: Using the Batch File (Easiest)

Use the provided `start_cloudsql_proxy.bat` file:
1. Double-click the file to start the proxy
2. The proxy will start and connect to your instance
3. Leave the window open while you need the connection

### Method 2: Manual Command Line

1. Open Command Prompt or PowerShell
2. Navigate to your Cloud SQL Proxy directory
3. Run one of the following commands:

**With Application Default Credentials:**
```
cloud-sql-proxy.exe gaia-capstone6-prd:us-central1:kktweb-app
```

**With Service Account Key:**
```
cloud-sql-proxy.exe -credentials-file=credentials.json gaia-capstone6-prd:us-central1:kktweb-app
```

**With specific port (recommended):**
```
cloud-sql-proxy.exe -instances=gaia-capstone6-prd:us-central1:kktweb-app=tcp:5432
```

## Step 4: Configure Your Application

Update your `.env` file to use the proxy connection:

```env
# Use proxy connection method
CLOUD_SQL_CONNECTION_METHOD=cloud_sql_proxy

# Proxy connection settings
CLOUD_SQL_PROXY_PORT=5432
CLOUD_SQL_PROXY_HOST=localhost

# Database connection (via proxy)
DB_HOST=localhost
DB_PORT=5432
DB_NAME=kktweb_app
DB_USER=kkt_user
DB_PASSWORD=a%4h()q^|}Jhg&8O
```

## Step 5: Test the Connection

Use the provided `test_proxy_connection.py` script to verify the connection:

1. Make sure the Cloud SQL Proxy is running
2. Run the test script:
   ```
   python test_proxy_connection.py
   ```
3. Verify that you see a successful connection message

## Step 6: Run Your Application

1. Start the Cloud SQL Proxy (if not already running)
2. Run your application normally:
   ```
   npm run dev
   ```
3. Your application will now connect through the proxy

## Troubleshooting

### Common Issues and Solutions

**1. Proxy fails to start**
- Check your authentication credentials
- Ensure you have the necessary IAM permissions
- Verify the instance connection name is correct

**2. Connection timeout**
- Ensure the proxy is running before starting your application
- Check if the port (5432) is not blocked by firewall
- Try running the proxy with verbose logging: `cloud-sql-proxy.exe -verbose gaia-capstone6-prd:us-central1:kktweb-app`

**3. Authentication errors**
- Run `gcloud auth application-default login` again
- If using service account, verify the JSON key file path and permissions
- Check that the service account has the "Cloud SQL Client" role

**4. Port already in use**
- Change the proxy port: `cloud-sql-proxy.exe -instances=gaia-capstone6-prd:us-central1:kktweb-app=tcp:5433`
- Update your `.env` file to use the new port

### Useful Commands

**Check proxy status:**
```
netstat -an | findstr :5432
```

**Kill proxy process:**
```
taskkill /f /im cloud-sql-proxy.exe
```

**Test connection with psql (if installed):**
```
psql -h localhost -p 5432 -U kkt_user -d kktweb_app
```

## Advanced Configuration

### Running as a Windows Service

For production environments, you can run the proxy as a Windows service:

1. Install NSSM (Non-Sucking Service Manager)
2. Create a service with:
   ```
   nssm install CloudSQLProxy "C:\cloud-sql-proxy\cloud-sql-proxy.exe"
   nssm set CloudSQLProxy Arguments "-instances=gaia-capstone6-prd:us-central1:kktweb-app=tcp:5432"
   nssm start CloudSQLProxy
   ```

### Multiple Instances

If you need to connect to multiple instances:
```
cloud-sql-proxy.exe -instances=instance1=tcp:5432,instance2=tcp:5433
```

## Security Best Practices

1. Never commit service account keys to version control
2. Use Application Default Credentials when possible
3. Grant minimum necessary IAM permissions
4. Regularly rotate service account keys
5. Monitor proxy logs for unusual activity

## Next Steps

Once the proxy is working:
1. Update your deployment scripts to start the proxy
2. Configure monitoring for the proxy service
3. Set up automatic restart on failure
4. Document the proxy setup for your team

## Support

If you encounter issues:
1. Check the [Cloud SQL Proxy documentation](https://cloud.google.com/sql/docs/mysql/sql-proxy)
2. Review the proxy logs for error messages
3. Verify IAM permissions in Google Cloud Console
4. Test with the provided connection script