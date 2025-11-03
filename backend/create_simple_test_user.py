#!/usr/bin/env python3
"""
Simple script to create a test user for login testing
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import User
from passlib.context import CryptContext

# Database configuration
DATABASE_URL = "postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app"

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_test_user():
    """Create a test user with known credentials"""
    try:
        # Create database engine and session
        engine = create_engine(DATABASE_URL)
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
        db = SessionLocal()
        
        # Test credentials
        email = "test@example.com"
        password = "password123"
        
        # Check if user already exists
        existing_user = db.query(User).filter(User.email == email).first()
        if existing_user:
            print(f"✅ Test user already exists: {email}")
            print(f"   Use password: {password}")
            return True
        
        # Create new test user
        hashed_password = pwd_context.hash(password)
        
        test_user = User(
            username="testuser",
            email=email,
            password_hash=hashed_password,
            first_name="Test",
            last_name="User"
        )
        
        db.add(test_user)
        db.commit()
        db.refresh(test_user)
        
        print(f"✅ Test user created successfully!")
        print(f"   Email: {email}")
        print(f"   Password: {password}")
        print(f"   User ID: {test_user.id}")
        
        db.close()
        return True
        
    except Exception as e:
        print(f"❌ Error creating test user: {e}")
        return False

if __name__ == "__main__":
    create_test_user()