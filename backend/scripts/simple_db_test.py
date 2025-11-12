#!/usr/bin/env python3
"""
Simple PostgreSQL connection test
"""

import sys
import os
import psycopg2
from sqlalchemy import create_engine, text

# Add the parent directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_direct_psycopg2():
    """Test direct psycopg2 connection"""
    try:
        print("Testing direct psycopg2 connection...")
        conn = psycopg2.connect(
            host="localhost",
            port=5432,
            database="kktweb_app",
            user="kkt_user",
            password="kkt_password123"
        )
        cursor = conn.cursor()
        cursor.execute("SELECT version();")
        version = cursor.fetchone()[0]
        print(f"✅ Direct connection successful!")
        print(f"   PostgreSQL version: {version}")
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"❌ Direct connection failed: {e}")
        return False

def test_sqlalchemy_connection():
    """Test SQLAlchemy connection"""
    try:
        print("\nTesting SQLAlchemy connection...")
        database_url = "postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app"
        engine = create_engine(database_url)
        
        with engine.connect() as conn:
            result = conn.execute(text("SELECT current_user, current_database();"))
            row = result.fetchone()
            print(f"✅ SQLAlchemy connection successful!")
            print(f"   Connected as: {row[0]} to database: {row[1]}")
        return True
    except Exception as e:
        print(f"❌ SQLAlchemy connection failed: {e}")
        return False

def test_app_config():
    """Test using app configuration"""
    try:
        print("\nTesting app configuration...")
        from config import DATABASE_URL
        print(f"   DATABASE_URL from config: {DATABASE_URL}")
        
        engine = create_engine(DATABASE_URL)
        with engine.connect() as conn:
            result = conn.execute(text("SELECT COUNT(*) FROM users;"))
            count = result.fetchone()[0]
            print(f"✅ App config connection successful!")
            print(f"   Users table has {count} records")
        return True
    except Exception as e:
        print(f"❌ App config connection failed: {e}")
        return False

def main():
    """Run all tests"""
    print("========================================")
    print("  Simple PostgreSQL Connection Test")
    print("========================================")
    
    tests = [
        test_direct_psycopg2,
        test_sqlalchemy_connection,
        test_app_config
    ]
    
    passed = 0
    for test_func in tests:
        if test_func():
            passed += 1
    
    print(f"\n========================================")
    print(f"  Results: {passed}/{len(tests)} tests passed")
    print("========================================")
    
    return passed == len(tests)

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)