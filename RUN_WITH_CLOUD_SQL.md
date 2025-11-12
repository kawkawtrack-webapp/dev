# Quick Start: Running KawKawTrack with Cloud SQL

This guide provides quick instructions to run the KawKawTrack application with Google Cloud SQL database.

## Prerequisites

- Cloud SQL Proxy is installed in the project root
- `.env` file is configured with Cloud SQL settings
- All Python dependencies are installed

## Step-by-Step Instructions

### 1. Start Cloud SQL Proxy

Open a terminal and run:

```bash
# Option 1: Use the batch file
start_cloudsql_proxy.bat

# Option 2: Run manually
./cloud-sql-proxy.exe gaia-capstone6-prd:us-central1:kktweb-app --port 5433
```

The proxy should show:
```
2025/11/10 20:47:00 Ready for new connections
```

### 2. Verify Proxy Connection

Check that the proxy is listening on port 5433:

```bash
netstat -an | findstr 5433
```

You should see:
```
TCP    127.0.0.1:5433         0.0.0.0:0              LISTENING
```

### 3. Test Database Connection

Run the connection test:

```bash
python test_cloudsql_connection.py
```

Expected output:
```
Testing Cloud SQL connection via proxy...
Connection: postgresql://kkt_user:***@localhost:5433/kktweb_app
SUCCESS: Connected to PostgreSQL
Version: PostgreSQL 17.6 on x86_64-pc-linux-gnu...
Tables in public schema: 15
```

### 4. Start the Backend Server

In a new terminal:

```bash
cd backend
python run_server.py
```

Expected output:
```
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 5. Start the Frontend

In another new terminal:

```bash
npm run dev
```

Expected output:
```
  VITE v5.x.x  ready in 500 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
```

### 6. Verify Application is Running

Open your browser and navigate to:
- Frontend: http://localhost:3000
- API Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/

## Common Commands

### Test Database Operations
```bash
python test_cloudsql_operations.py
```

### Check Configuration
```bash
cd backend
python -c "from config import DATABASE_URL, DATABASE_TYPE; print(f'DB Type: {DATABASE_TYPE}'); print(f'DB URL: {DATABASE_URL}')"
```

### Restart Services
1. Stop the proxy (Ctrl+C in proxy terminal)
2. Stop the backend (Ctrl+C in backend terminal)
3. Stop the frontend (Ctrl+C in frontend terminal)
4. Repeat steps 1-5 above

## Troubleshooting

### Proxy Issues
- **Error**: `connection to server at "localhost", port 5433 failed`
- **Solution**: Make sure Cloud SQL proxy is running

### Database Connection Issues
- **Error**: `FATAL: password authentication failed`
- **Solution**: Check credentials in `.env` file

### Application Won't Start
- **Error**: `ModuleNotFoundError`
- **Solution**: Install dependencies: `pip install -r backend/requirements.txt`

## Environment Variables

Key variables in `.env` file:

```bash
DB_TYPE=cloudsql
CLOUD_SQL_CONNECTION_METHOD=cloud_sql_proxy
CLOUD_SQL_PROXY_PORT=5433
CLOUD_SQL_DB_NAME=kktweb_app
CLOUD_SQL_DB_USER=kkt_user
CLOUD_SQL_DB_PASSWORD=a%4h()q^|}Jhg&8O
```

## Success Indicators

You know everything is working when:

1. ✅ Proxy is running and listening on port 5433
2. ✅ Database connection test passes
3. ✅ Backend server starts without errors
4. ✅ Frontend loads successfully
5. ✅ API endpoints respond correctly

## Need Help?

- Check the full documentation: `CLOUD_SQL_SETUP_GUIDE.md`
- Review migration report: `database_migration_report.md`
- Check proxy setup: `SETUP_CLOUD_SQL_PROXY.md`

---

**Quick Start Complete!** Your KawKawTrack application is now running with Google Cloud SQL.