#!/usr/bin/env python3
"""
Database Initialization Script for KKT Application
"""

import sys
import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from models import Base, User
from config import DATABASE_URL
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

def create_database_if_not_exists():
    """Create the database if it doesn't exist"""
    try:
        # Parse the DATABASE_URL to get connection details
        if DATABASE_URL.startswith('postgresql://'):
            # Extract connection details from URL
            url_parts = DATABASE_URL.replace('postgresql://', '').split('@')
            user_pass = url_parts[0].split(':')
            host_db = url_parts[1].split('/')
            host_port = host_db[0].split(':')
            
            user = user_pass[0]
            password = user_pass[1]
            host = host_port[0]
            port = int(host_port[1]) if len(host_port) > 1 else 5432
            database = host_db[1]
            
            print(f"Attempting to create database '{database}' if it doesn't exist...")
            
            # Try different passwords for postgres user
            postgres_passwords = ['', 'postgres', 'admin', '123456']
            
            for pg_password in postgres_passwords:
                try:
                    # Connect to PostgreSQL server (default database)
                    conn = psycopg2.connect(
                        host=host,
                        port=port,
                        user='postgres',
                        password=pg_password,
                        database='postgres'
                    )
                    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
                    cursor = conn.cursor()
                    
                    print(f"✓ Connected to PostgreSQL as postgres user")
                    
                    # Check if database exists
                    cursor.execute(f"SELECT 1 FROM pg_database WHERE datname = '{database}';")
                    exists = cursor.fetchone()
                    
                    if not exists:
                        # Create database
                        cursor.execute(f'CREATE DATABASE "{database}";')
                        print(f'✓ Database "{database}" created successfully')
                    else:
                        print(f'✓ Database "{database}" already exists')
                    
                    # Check if user exists
                    cursor.execute(f"SELECT 1 FROM pg_roles WHERE rolname = '{user}';")
                    user_exists = cursor.fetchone()
                    
                    if not user_exists:
                        # Create user
                        cursor.execute(f"CREATE USER {user} WITH PASSWORD '{password}';")
                        print(f'✓ User "{user}" created successfully')
                    else:
                        print(f'✓ User "{user}" already exists')
                        # Update password in case it's different
                        cursor.execute(f"ALTER USER {user} WITH PASSWORD '{password}';")
                        print(f'✓ User "{user}" password updated')
                    
                    # Grant privileges
                    cursor.execute(f'GRANT ALL PRIVILEGES ON DATABASE "{database}" TO {user};')
                    print(f'✓ Privileges granted to "{user}"')
                    
                    cursor.close()
                    conn.close()
                    
                    # Connect to the new database to grant schema privileges
                    conn = psycopg2.connect(
                        host=host,
                        port=port,
                        user='postgres',
                        password=pg_password,
                        database=database
                    )
                    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
                    cursor = conn.cursor()
                    
                    # Grant schema privileges
                    cursor.execute(f'GRANT ALL ON SCHEMA public TO {user};')
                    cursor.execute(f'GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO {user};')
                    cursor.execute(f'GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO {user};')
                    print(f'✓ Schema privileges granted to "{user}"')
                    
                    cursor.close()
                    conn.close()
                    return True
                    
                except psycopg2.OperationalError as e:
                    if "password authentication failed" in str(e):
                        continue
                    else:
                        print(f"✗ Connection error: {e}")
                        continue
                except Exception as e:
                    print(f"✗ Error: {e}")
                    continue
            
            print("✗ Could not connect to PostgreSQL with any common passwords.")
            return False
            
    except Exception as e:
        print(f"✗ Error parsing DATABASE_URL or connecting to PostgreSQL: {e}")
        return False

def init_database():
    """Initialize the database with tables"""
    try:
        print(f"Connecting to database: {DATABASE_URL}")
        
        # Create database and user if needed
        if not create_database_if_not_exists():
            print("✗ Failed to create database. Continuing with table creation...")
        
        # Create engine and tables
        engine = create_engine(DATABASE_URL, echo=True)
        
        print("Creating database tables...")
        Base.metadata.create_all(bind=engine)
        print("✓ Database tables created successfully!")
        
        # Test connection
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
        db = SessionLocal()
        
        # Test query
        result = db.execute(text("SELECT 1")).fetchone()
        print(f"✓ Database connection test successful: {result}")
        
        # Check if we have any users
        user_count = db.query(User).count()
        print(f"✓ Current user count: {user_count}")
        
        db.close()
        print("✓ Database initialization completed successfully!")
        return True
        
    except Exception as e:
        print(f"✗ Database initialization failed: {e}")
        return False

if __name__ == "__main__":
    print("KKT Database Initialization")
    print("=" * 40)
    
    success = init_database()
    if success:
        print("\n✓ Database is ready for use!")
        sys.exit(0)
    else:
        print("\n✗ Database initialization failed!")
        sys.exit(1)