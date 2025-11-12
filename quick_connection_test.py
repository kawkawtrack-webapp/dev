#!/usr/bin/env python3
"""
Quick Cloud SQL Connection Test

This script tests the connection to your Cloud SQL instance after adding
your IP to the Authorized Networks.

Usage:
    python quick_connection_test.py
"""

import os
import sys
import time
from datetime import datetime

def test_connection():
    """Test connection to Cloud SQL using the application's configuration."""
    
    print("=" * 60)
    print("Cloud SQL Connection Test")
    print("=" * 60)
    print(f"Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Check if we're in the right directory
    if not os.path.exists('.env'):
        print("❌ Error: .env file not found!")
        print("Please run this script from the project root directory.")
        return False
    
    # Load environment variables
    from dotenv import load_dotenv
    load_dotenv()
    
    # Display connection info (without sensitive data)
    print("Connection Configuration:")
    print(f"  - Cloud SQL Instance: {os.getenv('CLOUD_SQL_CONNECTION_NAME', 'Not configured')}")
    print(f"  - Public IP: {os.getenv('CLOUD_SQL_PUBLIC_IP', 'Not configured')}")
    print(f"  - Database: {os.getenv('CLOUD_SQL_DB_NAME', 'Not configured')}")
    print(f"  - User: {os.getenv('CLOUD_SQL_DB_USER', 'Not configured')}")
    print(f"  - SSL Mode: {os.getenv('CLOUD_SQL_SSL_MODE', 'Not configured')}")
    print(f"  - Connection Method: {os.getenv('CLOUD_SQL_CONNECTION_METHOD', 'Not configured')}")
    print()
    
    # Test the connection
    print("Testing connection...")
    print("-" * 40)
    
    try:
        # Import the Cloud SQL connector
        from backend.utils.cloudsql_connector import CloudSQLConnector
        
        # Create connector instance
        connector = CloudSQLConnector()
        
        # Get connection info
        conn_info = connector.get_connection_info()
        print(f"Connection method: {conn_info['connection_method']}")
        print(f"Database: {conn_info['database_name']}")
        print(f"SSL mode: {conn_info['ssl_mode']}")
        print()
        
        # Test the connection
        print("Attempting to connect...")
        start_time = time.time()
        
        success = connector.test_connection()
        
        elapsed_time = time.time() - start_time
        
        if success:
            print(f"✅ Connection successful! (took {elapsed_time:.2f} seconds)")
            print()
            print("Your IP has been successfully added to the Authorized Networks.")
            print("You can now start your application and connect to the database.")
            return True
        else:
            print(f"❌ Connection failed after {elapsed_time:.2f} seconds")
            print()
            print("Troubleshooting steps:")
            print("1. Verify you've added your IP (140.82.192.222/32) to Authorized Networks")
            print("2. Wait a few more minutes for changes to take effect")
            print("3. Check that your Cloud SQL instance is running")
            print("4. Verify your SSL settings match the instance configuration")
            print("5. Ensure your firewall isn't blocking outbound connections")
            return False
            
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure you're in the project root directory and all dependencies are installed.")
        return False
        
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        print()
        print("Common issues:")
        print("- IP not yet added to Authorized Networks")
        print("- SSL configuration mismatch")
        print("- Network connectivity issues")
        print("- Incorrect credentials")
        return False
    
    finally:
        print()
        print("=" * 60)
        print(f"Test completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)

def main():
    """Main function to run the connection test."""
    success = test_connection()
    
    if success:
        print("\n🎉 Next steps:")
        print("1. Start your backend server: python backend/run_server.py")
        print("2. Start your frontend: npm run dev")
        print("3. Test the full application")
        sys.exit(0)
    else:
        print("\n📚 For help, refer to ADD_IP_TO_AUTHORIZED_NETWORKS.md")
        sys.exit(1)

if __name__ == "__main__":
    main()