# Cloud SQL Connectivity Test Instructions for Windows

This guide provides step-by-step instructions for testing your Cloud SQL database connection on Windows.

## Quick Start (Easiest Method)

1. **Download the files**
   - Make sure you have these two files in the same directory:
     - `test_cloudsql_simple.py` (the test script)
     - `test_cloudsql.bat` (the Windows batch file)

2. **Run the test**
   - Double-click on `test_cloudsql.bat`
   - Or open Command Prompt, navigate to the directory, and run:
     ```
     test_cloudsql.bat
     ```

3. **Check the results**
   - The script will automatically install required packages
   - It will test the connection and show clear success/failure messages
   - If it fails, follow the troubleshooting steps below

## Detailed Instructions

### Prerequisites

1. **Python 3.7+**
   - Download from: https://python.org
   - During installation, check "Add Python to PATH"

2. **Network Access**
   - Ensure your firewall allows outbound connections on port 5432
   - If you're behind a corporate firewall, you may need to whitelist the database IP

### Configuration

The test script will look for a `.env` file in the current directory with these settings:

```env
# Cloud SQL Connection Settings
CLOUD_SQL_CONNECTION_NAME=gaia-capstone6-prd:us-central1:kktweb-app
CLOUD_SQL_PUBLIC_IP=34.72.34.171
CLOUD_SQL_DB_NAME=kktweb_app
CLOUD_SQL_DB_USER=kkt_user
CLOUD_SQL_DB_PASSWORD=a%4h()q^|}Jhg&8O
```

If no `.env` file is found, the script will use the default values shown above.

### Running the Test

#### Method 1: Using the Batch File (Recommended)

1. Open File Explorer and navigate to the directory containing the test files
2. Double-click `test_cloudsql.bat`
3. Follow the on-screen prompts

#### Method 2: Using Command Prompt

1. Open Command Prompt (cmd)
2. Navigate to the test directory:
   ```
   cd path\to\your\test\files
   ```
3. Run the batch file:
   ```
   test_cloudsql.bat
   ```

#### Method 3: Running the Python Script Directly

1. Open Command Prompt
2. Navigate to the test directory
3. Install required packages:
   ```
   pip install sqlalchemy psycopg2-binary python-dotenv
   ```
4. Run the test script:
   ```
   python test_cloudsql_simple.py
   ```

### Understanding the Test Output

The test will show:

1. **Module Imports** - Verifies required packages are installed
2. **Environment Configuration** - Shows database connection settings
3. **Connection String** - Displays how it's connecting to the database
4. **Database Connection** - Tests the actual connection

#### Success Indicators
- ✅ Green checkmarks for successful steps
- "Connection successful!" message
- Response time in milliseconds
- PostgreSQL version information

#### Failure Indicators
- ❌ Red X marks for failed steps
- Error messages with specific details
- Troubleshooting suggestions

### Troubleshooting

#### Common Issues and Solutions

1. **"Python is not installed"**
   - Install Python from https://python.org
   - Make sure to check "Add Python to PATH" during installation

2. **"Missing required package" errors**
   - Run: `pip install sqlalchemy psycopg2-binary python-dotenv`
   - If psycopg2 fails, try: `pip install sqlalchemy pg8000 python-dotenv`

3. **"Connection failed (OperationalError)"**
   - Check if the database IP address is correct
   - Verify your credentials in the .env file
   - Ensure your network allows outbound connections
   - Check if the database instance is running

4. **"No .env file found"**
   - Create a `.env` file with your database credentials
   - Or use the default values (not recommended for production)

5. **Firewall Issues**
   - Allow outbound connections on port 5432
   - For corporate networks, contact your IT department
   - The database IP is: `34.72.34.171`

6. **SSL/TLS Errors**
   - Ensure your system trusts SSL certificates
   - Update your Windows certificates if needed

#### Advanced Troubleshooting

1. **Test Network Connectivity**
   ```
   ping 34.72.34.171
   telnet 34.72.34.171 5432
   ```

2. **Check Python Environment**
   ```
   python --version
   pip list
   ```

3. **Manual Connection Test**
   You can also test using a PostgreSQL client like pgAdmin or DBeaver with these settings:
   - Host: `34.72.34.171`
   - Port: `5432`
   - Database: `kktweb_app`
   - Username: `kkt_user`
   - Password: `a%4h()q^|}Jhg&8O`

### Running from Any Directory

To run the test from any directory:

1. **Copy the files to your desired location**
   - The test script is designed to work from any directory
   - It automatically finds the backend modules

2. **Create a shortcut** (optional)
   - Right-click on `test_cloudsql.bat`
   - Send to > Desktop (create shortcut)
   - Now you can run it from your desktop

3. **Add to PATH** (advanced)
   - Add the directory containing the test files to your Windows PATH
   - Then you can run `test_cloudsql` from anywhere

### Virtual Environment (Recommended)

For better package management:

1. **Create virtual environment**
   ```
   python -m venv cloudsql_test_env
   ```

2. **Activate it**
   ```
   cloudsql_test_env\Scripts\activate
   ```

3. **Install packages**
   ```
   pip install sqlalchemy psycopg2-binary python-dotenv
   ```

4. **Run the test**
   ```
   python test_cloudsql_simple.py
   ```

### Getting Help

If you continue to experience issues:

1. Check the error messages carefully
2. Ensure all prerequisites are met
3. Try running from a different network
4. Contact your system administrator if behind a corporate firewall

### Security Notes

- The database credentials are included in this test for convenience
- In production, always use secure credential management
- Don't commit credentials to version control
- Consider using environment variables or secret management services