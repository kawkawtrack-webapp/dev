#!/usr/bin/env python3
"""
Create a test user for the application
"""

import sys
import os
from datetime import datetime

# Add the parent directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import SessionLocal
from models import User
from passlib.context import CryptContext

# Use the same password context as the auth service
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_test_user():
    """Create a test user"""
    db = SessionLocal()
    
    try:
        # Check if user already exists
        existing_user = db.query(User).filter(User.email == "test@example.com").first()
        if existing_user:
            print("✅ Test user already exists: test@example.com")
            return
        
        # Hash password
        password = "password123"
        hashed_password = pwd_context.hash(password)
        
        # Create test user
        test_user = User(
            username="testuser",
            email="test@example.com",
            hashed_password=hashed_password,
            first_name="Test",
            last_name="User",
            created_at=datetime.utcnow()
        )
        
        db.add(test_user)
        db.commit()
        
        print("✅ Test user created successfully!")
        print("   Email: test@example.com")
        print("   Password: password123")
        
    except Exception as e:
        print(f"❌ Error creating test user: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_test_user()