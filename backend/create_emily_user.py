#!/usr/bin/env python3
"""
Script to create Emily Wong user for login testing
"""

import bcrypt
from sqlalchemy import create_engine, text
from config import DATABASE_URL
from datetime import datetime

def create_emily_user():
    """Create Emily Wong user with email emily.wong@outlook.com"""
    
    # User details
    username = "emily_wong"
    email = "emily.wong@outlook.com"
    password = "password123"
    first_name = "Emily"
    last_name = "Wong"
    
    # Hash the password
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    try:
        engine = create_engine(DATABASE_URL)
        with engine.connect() as conn:
            # Check if user already exists
            existing_user = conn.execute(
                text("SELECT id FROM users WHERE email = :email OR username = :username"),
                {"email": email, "username": username}
            ).fetchone()
            
            if existing_user:
                print(f"❌ User with email {email} or username {username} already exists!")
                return False
            
            # Insert new user
            result = conn.execute(text("""
                INSERT INTO users (
                    username, email, hashed_password, first_name, last_name,
                    date_of_birth, gender, phone_number, height, weight,
                    activity_level, health_goals, dietary_preferences,
                    allergies, medical_conditions, is_active, is_verified,
                    created_at, updated_at
                ) VALUES (
                    :username, :email, :hashed_password, :first_name, :last_name,
                    :date_of_birth, :gender, :phone_number, :height, :weight,
                    :activity_level, :health_goals, :dietary_preferences,
                    :allergies, :medical_conditions, :is_active, :is_verified,
                    :created_at, :updated_at
                ) RETURNING id
            """), {
                "username": username,
                "email": email,
                "hashed_password": hashed_password,
                "first_name": first_name,
                "last_name": last_name,
                "date_of_birth": datetime(1992, 8, 15),
                "gender": "female",
                "phone_number": "+60123456789",
                "height": 165.0,
                "weight": 58.0,
                "activity_level": "moderately_active",
                "health_goals": "maintain_weight",
                "dietary_preferences": "none",
                "allergies": "[]",
                "medical_conditions": "[]",
                "is_active": True,
                "is_verified": True,
                "created_at": datetime.now(),
                "updated_at": datetime.now()
            })
            
            user_id = result.fetchone()[0]
            conn.commit()
            
            print(f"✅ Successfully created user Emily Wong!")
            print(f"   User ID: {user_id}")
            print(f"   Username: {username}")
            print(f"   Email: {email}")
            print(f"   Password: {password}")
            
            return True
            
    except Exception as e:
        print(f"❌ Error creating user: {e}")
        return False

if __name__ == "__main__":
    create_emily_user()