#!/usr/bin/env python3
"""
Cloud SQL Proxy Connection Test Script

This script tests the connection to Cloud SQL through the Cloud SQL Proxy.
It verifies that the proxy is running and can successfully connect to the database.
"""

import os
import sys
import time
import psycopg2
from psycopg2 import OperationalError
from dotenv import load_dotenv

def load_environment():
    """Load environment variables from .env file"""
    print("Loading environment variables...")
    load_dotenv()
    
    # Get proxy connection settings
    config = {
        'host': os.getenv('CLOUD_SQL_PROXY_HOST', 'localhost'),
        'port': os.getenv('CLOUD_SQL_PROXY_PORT', '5432'),
        'database': os.getenv('CLOUD_SQL_DB_NAME', 'kktweb_app'),
        'user': os.getenv('CLOUD_SQL_DB_USER', 'kkt_user'),
        'password': os.getenv('CLOUD_SQL_DB_PASSWORD', '')
    }
    
    # Fallback to generic DB settings if Cloud SQL settings are not available
    if not config['password']:
        config['password'] = os.getenv('DB_PASSWORD', '')
    
    print(f"Connection configuration:")
    print(f"  Host: {config['host']}")
    print(f"  Port: {config['port']}")
    print(f"  Database: {config['database']}")
    print(f"  User: {config['user']}")
    print(f"  Password: {'*' * len(config['password']) if config['password'] else '(not set)'}")
    
    return config

def test_proxy_connection(config, max_retries=5, retry_delay=2):
    """Test connection to Cloud SQL through proxy"""
    print("\n" + "="*60)
    print("Testing Cloud SQL Proxy Connection")
    print("="*60)
    
    for attempt in range(1, max_retries + 1):
        print(f"\nAttempt {attempt}/{max_retries}")
        
        try:
            # Attempt to connect
            print("Attempting to connect to database...")
            connection = psycopg2.connect(
                host=config['host'],
                port=config['port'],
                database=config['database'],
                user=config['user'],
                password=config['password'],
                connect_timeout=10
            )
            
            print("✅ Connection successful!")
            
            # Test a simple query
            with connection.cursor() as cursor:
                cursor.execute("SELECT version();")
                version = cursor.fetchone()
                print(f"✅ Database version: {version[0]}")
                
                # Test table access
                cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' LIMIT 5;")
                tables = cursor.fetchall()
                print(f"✅ Found {len(tables)} tables in public schema:")
                for table in tables:
                    print(f"   - {table[0]}")
            
            connection.close()
            print("\n✅ All tests passed! Proxy connection is working correctly.")
            return True
            
        except OperationalError as e:
            error_msg = str(e)
            print(f"❌ Connection failed: {error_msg}")
            
            # Provide specific guidance based on error
            if "connection refused" in error_msg.lower():
                print("💡 Suggestion: Make sure the Cloud SQL Proxy is running")
                print("   Run: start_cloudsql_proxy.bat")
            elif "timeout" in error_msg.lower():
                print("💡 Suggestion: Connection timed out. Check if proxy is starting up")
            elif "authentication" in error_msg.lower() or "password" in error_msg.lower():
                print("💡 Suggestion: Check database credentials in .env file")
            elif "database" in error_msg.lower() and "does not exist" in error_msg.lower():
                print("💡 Suggestion: Database name might be incorrect")
            
            if attempt < max_retries:
                print(f"Retrying in {retry_delay} seconds...")
                time.sleep(retry_delay)
            else:
                print("\n❌ All connection attempts failed.")
                return False
                
        except Exception as e:
            print(f"❌ Unexpected error: {str(e)}")
            if attempt < max_retries:
                print(f"Retrying in {retry_delay} seconds...")
                time.sleep(retry_delay)
            else:
                print("\n❌ All attempts failed with unexpected errors.")
                return False
    
    return False

def check_proxy_process():
    """Check if Cloud SQL Proxy process is running"""
    print("\nChecking for Cloud SQL Proxy process...")
    try:
        import subprocess
        result = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq cloud-sql-proxy.exe'], 
                              capture_output=True, text=True)
        if 'cloud-sql-proxy.exe' in result.stdout:
            print("✅ Cloud SQL Proxy process is running")
            return True
        else:
            print("❌ Cloud SQL Proxy process not found")
            return False
    except Exception as e:
        print(f"⚠️ Could not check proxy process: {str(e)}")
        return None

def check_port_listening(config):
    """Check if the proxy port is listening"""
    print(f"\nChecking if port {config['port']} is listening...")
    try:
        import socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)
        result = sock.connect_ex((config['host'], int(config['port'])))
        sock.close()
        
        if result == 0:
            print(f"✅ Port {config['port']} is open and listening")
            return True
        else:
            print(f"❌ Port {config['port']} is not accessible")
            return False
    except Exception as e:
        print(f"⚠️ Could not check port: {str(e)}")
        return False

def main():
    """Main test function"""
    print("Cloud SQL Proxy Connection Test")
    print("=" * 60)
    
    # Load configuration
    config = load_environment()
    
    # Validate configuration
    if not config['password']:
        print("\n❌ ERROR: Database password not found in environment variables")
        print("Please check your .env file and ensure CLOUD_SQL_DB_PASSWORD is set")
        sys.exit(1)
    
    # Check proxy process
    proxy_running = check_proxy_process()
    
    # Check port
    port_open = check_port_listening(config)
    
    if proxy_running is False:
        print("\n❌ Cloud SQL Proxy is not running!")
        print("Please start the proxy first:")
        print("  1. Double-click start_cloudsql_proxy.bat")
        print("  2. Or run: cloud-sql-proxy.exe -instances=gaia-capstone6-prd:us-central1:kktweb-app=tcp:5432")
        print("\nThen run this test again.")
        sys.exit(1)
    
    if port_open is False:
        print("\n❌ Proxy port is not accessible!")
        print("The proxy might be starting up. Please wait a moment and try again.")
        sys.exit(1)
    
    # Test the connection
    success = test_proxy_connection(config)
    
    if success:
        print("\n" + "="*60)
        print("🎉 SUCCESS: Cloud SQL Proxy is working correctly!")
        print("You can now start your application with: npm run dev")
        print("="*60)
        sys.exit(0)
    else:
        print("\n" + "="*60)
        print("❌ FAILURE: Could not connect through Cloud SQL Proxy")
        print("\nTroubleshooting steps:")
        print("1. Ensure the proxy is running (check start_cloudsql_proxy.bat)")
        print("2. Verify your Google Cloud authentication")
        print("3. Check IAM permissions for Cloud SQL Client role")
        print("4. Review the proxy console output for errors")
        print("5. Try restarting the proxy")
        print("="*60)
        sys.exit(1)

if __name__ == "__main__":
    main()