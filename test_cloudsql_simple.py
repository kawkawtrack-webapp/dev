#!/usr/bin/env python3
"""
Simple Cloud SQL Connectivity Test Script

This script tests the connection to Google Cloud SQL PostgreSQL database.
It can be run from any directory and provides clear success/failure messages.

Usage:
    python test_cloudsql_simple.py

Requirements:
    - Python 3.7+
    - sqlalchemy
    - psycopg2-binary or pg8000
    - python-dotenv

The script will automatically look for a .env file in the current directory
or use the default configuration values.
"""

import os
import sys
import time
from datetime import datetime
from pathlib import Path

# Add the backend directory to Python path to import modules
script_dir = Path(__file__).parent.absolute()
backend_dir = script_dir / "backend"
if backend_dir.exists():
    sys.path.insert(0, str(backend_dir))

try:
    import sqlalchemy
    from sqlalchemy import create_engine, text
    from sqlalchemy.exc import SQLAlchemyError, OperationalError
    from dotenv import load_dotenv
except ImportError as e:
    print(f"❌ ERROR: Missing required package: {e}")
    print("\nPlease install the required packages:")
    print("pip install sqlalchemy psycopg2-binary python-dotenv")
    print("\nOr if you prefer pg8000:")
    print("pip install sqlalchemy pg8000 python-dotenv")
    sys.exit(1)

def print_header(message):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f" {message}")
    print("="*60)

def print_success(message):
    """Print a success message"""
    print(f"[SUCCESS] {message}")

def print_error(message):
    """Print an error message"""
    print(f"[ERROR] {message}")

def print_info(message):
    """Print an info message"""
    print(f"[INFO] {message}")

def test_basic_imports():
    """Test if all required modules can be imported"""
    print_header("Testing Module Imports")
    
    try:
        import sqlalchemy
        print_success(f"SQLAlchemy version: {sqlalchemy.__version__}")
    except ImportError as e:
        print_error(f"Failed to import SQLAlchemy: {e}")
        return False
    
    # Test for PostgreSQL driver
    postgres_driver = None
    try:
        import psycopg2
        postgres_driver = "psycopg2"
        print_success(f"PostgreSQL driver: psycopg2")
    except ImportError:
        try:
            import pg8000
            postgres_driver = "pg8000"
            print_success(f"PostgreSQL driver: pg8000")
        except ImportError:
            print_error("No PostgreSQL driver found (psycopg2 or pg8000)")
            return False
    
    try:
        from dotenv import load_dotenv
        print_success("python-dotenv available")
    except ImportError as e:
        print_error(f"Failed to import python-dotenv: {e}")
        return False
    
    return True

def load_environment():
    """Load environment variables from .env file"""
    print_header("Loading Environment Configuration")
    
    # Try to load .env from current directory
    env_path = Path(".env")
    if env_path.exists():
        load_dotenv(env_path)
        print_success(f"Loaded .env from: {env_path.absolute()}")
    else:
        print_info("No .env file found in current directory, using defaults")
    
    # Check for essential environment variables
    required_vars = [
        "CLOUD_SQL_CONNECTION_NAME",
        "CLOUD_SQL_PUBLIC_IP",
        "CLOUD_SQL_DB_NAME",
        "CLOUD_SQL_DB_USER",
        "CLOUD_SQL_DB_PASSWORD"
    ]
    
    missing_vars = []
    for var in required_vars:
        value = os.getenv(var)
        if value:
            # Mask password in output
            if "PASSWORD" in var:
                display_value = "*" * len(value)
            else:
                display_value = value
            print_success(f"{var}: {display_value}")
        else:
            missing_vars.append(var)
            print_error(f"{var}: NOT SET")
    
    if missing_vars:
        print_error(f"Missing required environment variables: {', '.join(missing_vars)}")
        return False
    
    return True

def build_connection_string():
    """Build the PostgreSQL connection string"""
    print_header("Building Connection String")
    
    # Get configuration from environment or defaults
    connection_name = os.getenv("CLOUD_SQL_CONNECTION_NAME", "gaia-capstone6-prd:us-central1:kktweb-app")
    public_ip = os.getenv("CLOUD_SQL_PUBLIC_IP", "34.72.34.171")
    db_name = os.getenv("CLOUD_SQL_DB_NAME", "kktweb_app")
    db_user = os.getenv("CLOUD_SQL_DB_USER", "kkt_user")
    db_password = os.getenv("CLOUD_SQL_DB_PASSWORD", "a%4h()q^|}Jhg&8O")
    
    # Build connection string for direct IP connection
    connection_string = (
        f"postgresql://{db_user}:{db_password}@{public_ip}:5432/{db_name}"
    )
    
    print_info(f"Connection Method: Direct IP")
    print_info(f"Server: {public_ip}:5432")
    print_info(f"Database: {db_name}")
    print_info(f"User: {db_user}")
    
    return connection_string

def test_database_connection(connection_string):
    """Test the database connection"""
    print_header("Testing Database Connection")
    
    try:
        print_info("Creating database engine...")
        engine = create_engine(
            connection_string,
            connect_args={
                "connect_timeout": 10,
                "sslmode": "require"
            },
            pool_pre_ping=True
        )
        
        print_info("Attempting to connect to database...")
        start_time = time.time()
        
        with engine.connect() as connection:
            # Test basic query
            result = connection.execute(text("SELECT 1 as test_value"))
            row = result.fetchone()
            
            end_time = time.time()
            connection_time = round((end_time - start_time) * 1000, 2)
            
            if row and row[0] == 1:
                print_success(f"Connection successful! (Response time: {connection_time}ms)")
                
                # Get database version
                try:
                    version_result = connection.execute(text("SELECT version()"))
                    version_info = version_result.fetchone()[0]
                    print_info(f"PostgreSQL version: {version_info}")
                except Exception:
                    pass
                
                # Test database access
                try:
                    tables_result = connection.execute(text("""
                        SELECT count(*) FROM information_schema.tables 
                        WHERE table_schema = 'public'
                    """))
                    table_count = tables_result.fetchone()[0]
                    print_info(f"Public tables found: {table_count}")
                except Exception:
                    pass
                
                return True
            else:
                print_error("Unexpected query result")
                return False
                
    except OperationalError as e:
        print_error(f"Connection failed (OperationalError): {e}")
        print_info("This usually means:")
        print_info("  - The database server is not reachable")
        print_info("  - Incorrect credentials or database name")
        print_info("  - Firewall blocking the connection")
        return False
        
    except SQLAlchemyError as e:
        print_error(f"Connection failed (SQLAlchemyError): {e}")
        return False
        
    except Exception as e:
        print_error(f"Connection failed (Unexpected error): {e}")
        return False

def main():
    """Main test function"""
    print_header("Cloud SQL Connectivity Test")
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Step 1: Test imports
    if not test_basic_imports():
        print_header("Test Failed")
        print_error("Cannot proceed due to missing dependencies")
        sys.exit(1)
    
    # Step 2: Load environment
    if not load_environment():
        print_header("Test Failed")
        print_error("Cannot proceed due to missing environment configuration")
        sys.exit(1)
    
    # Step 3: Build connection string
    connection_string = build_connection_string()
    
    # Step 4: Test connection
    if test_database_connection(connection_string):
        print_header("Test Completed Successfully")
        print_success("Cloud SQL connection is working properly!")
        sys.exit(0)
    else:
        print_header("Test Failed")
        print_error("Cloud SQL connection test failed")
        print_info("\nTroubleshooting tips:")
        print_info("1. Check if the database IP address is correct")
        print_info("2. Verify your credentials in the .env file")
        print_info("3. Ensure your network allows outbound connections to the database")
        print_info("4. Check if the database instance is running")
        sys.exit(1)

if __name__ == "__main__":
    main()