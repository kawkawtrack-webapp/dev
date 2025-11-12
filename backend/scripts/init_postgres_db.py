#!/usr/bin/env python3
"""
PostgreSQL Database initialization script
Run this after starting PostgreSQL with Docker to create tables
"""

import sys
import os
from datetime import datetime
import time

# Add the parent directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db.database import engine, SessionLocal
from models import Base, User
import bcrypt

def wait_for_postgres(max_retries=30, delay=2):
    """Wait for PostgreSQL to be ready"""
    print("Waiting for PostgreSQL to be ready...")
    
    for attempt in range(max_retries):
        try:
            # Try to connect to the database
            with engine.connect() as conn:
                conn.execute("SELECT 1")
            print("✅ PostgreSQL is ready!")
            return True
        except Exception as e:
            print(f"Attempt {attempt + 1}/{max_retries}: PostgreSQL not ready yet... ({e})")
            time.sleep(delay)
    
    print("❌ PostgreSQL failed to become ready within the timeout period")
    return False

def create_tables():
    """Create all database tables"""
    try:
        print("Creating database tables...")
        Base.metadata.create_all(bind=engine)
        print("✅ Database tables created successfully!")
        return True
    except Exception as e:
        print(f"❌ Error creating tables: {e}")
        return False

def create_test_user():
    """Create a test user"""
    db = SessionLocal()
    
    try:
        # Check if user already exists
        existing_user = db.query(User).filter(User.email == "test@example.com").first()
        if existing_user:
            print("✅ Test user already exists: test@example.com")
            return True
        
        # Hash password
        password = "password123"
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        
        # Create test user
        test_user = User(
            username="testuser",
            email="test@example.com",
            password_hash=hashed_password,
            full_name="Test User",
            created_at=datetime.utcnow()
        )
        
        db.add(test_user)
        db.commit()
        
        print("✅ Test user created successfully!")
        print("   Email: test@example.com")
        print("   Password: password123")
        return True
        
    except Exception as e:
        print(f"❌ Error creating test user: {e}")
        db.rollback()
        return False
    finally:
        db.close()

def main():
    """Main initialization function"""
    print("========================================")
    print("  KKT PostgreSQL Database Initialization")
    print("========================================")
    print()
    
    # Wait for PostgreSQL to be ready
    if not wait_for_postgres():
        print("❌ Cannot proceed without PostgreSQL connection")
        return False
    
    print()
    
    # Create tables
    if not create_tables():
        print("❌ Failed to create database tables")
        return False
    
    print()
    
    # Create test user
    if not create_test_user():
        print("❌ Failed to create test user")
        return False
    
    print()
    print("========================================")
    print("  Database initialization completed!")
    print("========================================")
    print()
    print("Your PostgreSQL database is ready to use!")
    print("You can now start your FastAPI application.")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)