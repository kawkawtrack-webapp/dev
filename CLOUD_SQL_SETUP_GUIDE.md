# Cloud SQL Setup Guide for KawKawTrack Application

This guide provides comprehensive instructions for setting up and running the KawKawTrack application with Google Cloud SQL PostgreSQL database.

## Overview

The KawKawTrack application has been successfully migrated to use Google Cloud SQL as the primary database. The application now connects to Cloud SQL through the Cloud SQL Proxy, which provides a secure and efficient connection method.

## Prerequisites

1. **Google Cloud Project** with Cloud SQL API enabled
2. **Cloud SQL PostgreSQL Instance** (already configured)
3. **Cloud SQL Proxy** downloaded and available
4. **Python 3.7+** with required packages installed
5. **Environment variables** configured in `.env` file

## Configuration Files

### 1. `.env` File (Root Directory)

The main configuration file contains all necessary Cloud SQL settings:

```bash
# Database Type
DB_TYPE=cloudsql

# Cloud SQL Connection Settings
CLOUD_SQL_CONNECTION_NAME=gaia-capstone6-prd:us-central1:kktweb-app
CLOUD_SQL_PUBLIC_IP=34.72.34.171
CLOUD_SQL_OUTGOING_IP=34.122.186.17
CLOUD_SQL_INSTANCE_ID=kktweb-app

# Database Credentials
CLOUD_SQL_DB_NAME=kktweb_app
CLOUD_SQL_DB_USER=kkt_user
CLOUD_SQL_DB_PASSWORD=a%4h()q^|}Jhg&8O

# Connection Method
CLOUD_SQL_CONNECTION_METHOD=cloud_sql_proxy

# Proxy Settings
CLOUD_SQL_PROXY_PORT=5433
```

### 2. `backend/config.py`

Main configuration module that loads database settings based on `DB_TYPE`:

- Automatically detects Cloud SQL configuration
- Falls back to local PostgreSQL if Cloud SQL config fails
- Supports connection pooling and timeout settings

### 3. `backend/config_cloudsql.py`

Dedicated Cloud SQL configuration module:

- Handles connection string building
- Manages connection pool settings
- Supports multiple connection methods (direct IP, proxy, Unix socket)

## Connection Methods

### 1. Cloud SQL Proxy (Recommended)

The application uses Cloud SQL Proxy for local development:

```bash
# Start the proxy
./cloud-sql-proxy.exe gaia-capstone6-prd:us-central1:kktweb-app --port 5433
```

The proxy creates a secure tunnel to the Cloud SQL instance on localhost:5433.

### 2. Direct IP Connection

For production environments, you can connect directly using the public IP:

```bash
# Connection string format
postgresql://user:password@public-ip:5432/database
```

### 3. Unix Socket (Cloud Run)

For deployment on Google Cloud Run:

```bash
# Connection string format
postgresql+pg8000://user:password//database?host=/cloudsql/connection-name
```

## Running the Application

### Step 1: Start Cloud SQL Proxy

```bash
# Windows
start_cloudsql_proxy.bat

# Or manually
./cloud-sql-proxy.exe gaia-capstone6-prd:us-central1:kktweb-app --port 5433
```

### Step 2: Verify Proxy Connection

```bash
# Check if proxy is listening
netstat -an | findstr 5433

# Test database connection
python test_cloudsql_connection.py
```

### Step 3: Start the Backend Application

```bash
# Navigate to backend directory
cd backend

# Run the FastAPI server
python run_server.py

# Or with uvicorn directly
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Step 4: Start the Frontend

```bash
# In a new terminal
npm run dev
```

## Testing the Setup

### 1. Test Database Connection

```bash
# Basic connection test
python test_cloudsql_connection.py

# Full operations test
python test_cloudsql_operations.py
```

### 2. Test API Endpoints

```bash
# Health check
curl http://localhost:8000/

# API documentation
http://localhost:8000/docs
```

## Database Schema

The Cloud SQL database contains the following tables:

- **users** - User accounts and profiles
- **food_entries** - Food tracking entries
- **hydration_entries** - Water intake tracking
- **timestamps** - Activity timestamps
- **emotions** - Emotion tracking data

## Connection Pool Configuration

The application uses SQLAlchemy connection pooling with these settings:

```python
{
    "pool_size": 10,           # Base number of connections
    "max_overflow": 20,        # Additional connections under load
    "pool_timeout": 30,        # Timeout for getting connection
    "pool_recycle": 3600,      # Recycle connections after 1 hour
    "pool_pre_ping": True      # Validate connections before use
}
```

## Security Considerations

1. **Credentials**: Database credentials are stored in `.env` file (not committed to version control)
2. **SSL**: All connections use SSL encryption (`sslmode=require`)
3. **Proxy**: Cloud SQL Proxy provides secure authentication without public IP exposure
4. **Network**: Authorized networks configured in Cloud SQL instance

## Troubleshooting

### Common Issues

1. **Proxy Not Running**
   ```
   ERROR: Connection to server at "localhost", port 5433 failed
   ```
   Solution: Start the Cloud SQL proxy

2. **Incorrect Credentials**
   ```
   ERROR: FATAL: password authentication failed for user "kkt_user"
   ```
   Solution: Verify credentials in `.env` file

3. **Network Issues**
   ```
   ERROR: timeout expired
   ```
   Solution: Check network connectivity and firewall settings

4. **Import Errors**
   ```
   ModuleNotFoundError: No module named 'backend'
   ```
   Solution: Ensure Python path includes project root

### Debug Commands

```bash
# Check proxy status
netstat -an | findstr 5433

# Test connection with psql
psql -h localhost -p 5433 -U kkt_user -d kktweb_app

# Check environment variables
python -c "from config import DATABASE_URL, DATABASE_TYPE; print(DATABASE_TYPE, DATABASE_URL)"
```

## Performance Optimization

1. **Connection Pooling**: Configured for optimal performance
2. **Query Optimization**: Use indexed columns for queries
3. **Batch Operations**: Use bulk inserts for multiple records
4. **Caching**: Implement Redis caching for frequently accessed data

## Monitoring

1. **Cloud SQL Metrics**: Monitor via Google Cloud Console
2. **Application Logs**: Check FastAPI logs for database errors
3. **Connection Health**: Use `test_db_connection()` function

## Backup and Recovery

1. **Automated Backups**: Enabled in Cloud SQL (7-day retention)
2. **Point-in-Time Recovery**: Available for critical data recovery
3. **Export/Import**: Can export data to Cloud Storage for archival

## Deployment Considerations

### Local Development
- Use Cloud SQL Proxy
- DB_TYPE=cloudsql in .env
- Connection method: cloud_sql_proxy

### Production (Cloud Run)
- Use Unix socket connection
- DB_TYPE=cloudsql in .env
- Connection method: cloud_sql_proxy (auto-detects Unix socket)

### Alternative Production
- Use direct IP with SSL
- Configure authorized networks
- Connection method: direct_ip

## Migration from Local PostgreSQL

The migration has been completed successfully:

1. All data transferred to Cloud SQL
2. Schema verified and consistent
3. Application configuration updated
4. Testing completed and verified

## Support

For issues related to:
- **Cloud SQL**: Google Cloud Support
- **Application**: Check application logs and GitHub issues
- **Proxy**: Refer to Cloud SQL Proxy documentation

---

**Last Updated**: 2025-11-10  
**Version**: 1.0  
**Status**: Production Ready