#!/usr/bin/env python3
"""
PostgreSQL Database Setup Script for KKT Application
"""

import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import sys

def setup_database():
    """Set up PostgreSQL database and user for KKT application"""
    
    # Try different common PostgreSQL passwords
    passwords_to_try = ['', 'postgres', 'admin', '123456']
    
    for password in passwords_to_try:
        try:
            print(f"Trying to connect with password: {'(empty)' if not password else '***'}")
            
            # Connect to PostgreSQL server (default database)
            conn = psycopg2.connect(
                host='127.0.0.1',
                port=5432,
                user='postgres',
                password=password,
                database='postgres'
            )
            conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
            cursor = conn.cursor()
            
            print("✓ Connected to PostgreSQL successfully!")
            
            # Create database
            try:
                cursor.execute('CREATE DATABASE kktweb_app;')
                print('✓ Database kktweb_app created successfully')
            except psycopg2.errors.DuplicateDatabase:
                print('✓ Database kktweb_app already exists')
            
            # Create user
            try:
                cursor.execute("CREATE USER kkt_user WITH PASSWORD 'kkt_password123';")
                print('✓ User kkt_user created successfully')
            except psycopg2.errors.DuplicateObject:
                print('✓ User kkt_user already exists')
                # Update password in case it's different
                cursor.execute("ALTER USER kkt_user WITH PASSWORD 'kkt_password123';")
                print('✓ User kkt_user password updated')
            
            # Grant privileges
            cursor.execute('GRANT ALL PRIVILEGES ON DATABASE kktweb_app TO kkt_user;')
            print('✓ Privileges granted to kkt_user')
            
            # Connect to the new database to grant schema privileges
            cursor.close()
            conn.close()
            
            # Connect to the new database
            conn = psycopg2.connect(
                host='127.0.0.1',
                port=5432,
                user='postgres',
                password=password,
                database='kktweb_app'
            )
            conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
            cursor = conn.cursor()
            
            # Grant schema privileges
            cursor.execute('GRANT ALL ON SCHEMA public TO kkt_user;')
            cursor.execute('GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO kkt_user;')
            cursor.execute('GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO kkt_user;')
            print('✓ Schema privileges granted to kkt_user')
            
            cursor.close()
            conn.close()
            print('✓ Database setup completed successfully!')
            return True
            
        except psycopg2.OperationalError as e:
            if "password authentication failed" in str(e):
                print(f"✗ Password authentication failed for: {'(empty)' if not password else '***'}")
                continue
            else:
                print(f"✗ Connection error: {e}")
                continue
        except Exception as e:
            print(f"✗ Error: {e}")
            continue
    
    print("✗ Could not connect to PostgreSQL with any common passwords.")
    print("Please check your PostgreSQL installation and password.")
    return False

if __name__ == "__main__":
    success = setup_database()
    if not success:
        sys.exit(1)