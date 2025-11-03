#!/usr/bin/env python3
"""
Debug script to test login authentication
"""
import sys
sys.path.append('.')

from database import get_db
from models import User
from routers.auth import authenticate_user, verify_password
from passlib.context import CryptContext

# Password hashing context (same as in auth.py)
pwd_context = CryptContext(
    schemes=["bcrypt"], 
    deprecated="auto",
    bcrypt__rounds=12,
    bcrypt__ident="2b"
)

def test_login_debug():
    """Test login authentication with debug information"""
    
    # Get database session
    db_gen = get_db()
    db = next(db_gen)
    
    try:
        # Test credentials
        test_cases = [
            ("demo@example.com", "password123"),
            ("demo@example.com", "demo123"),
            ("demo@example.com", "demopassword"),
            ("test@example.com", "password123"),
            ("test@example.com", "test123"),
            ("test@example.com", "testpassword"),
        ]
        
        print("=== LOGIN DEBUG TEST ===")
        print()
        
        # Get all users first
        users = db.query(User).all()
        print("Users in database:")
        for user in users:
            print(f"  Email: {user.email}")
            print(f"  Username: {user.username}")
            print(f"  Hashed Password: {user.hashed_password[:50]}...")
            print(f"  Active: {user.is_active}")
            print()
        
        print("Testing authentication:")
        print("-" * 50)
        
        for email, password in test_cases:
            print(f"\nTesting: {email} / {password}")
            
            # Get user by email
            user = db.query(User).filter(User.email == email).first()
            if not user:
                print(f"  ❌ User not found for email: {email}")
                continue
                
            print(f"  ✅ User found: {user.username}")
            print(f"  Password hash: {user.hashed_password[:50]}...")
            
            # Test password verification
            try:
                is_valid = verify_password(password, user.hashed_password)
                print(f"  Password verification: {'✅ VALID' if is_valid else '❌ INVALID'}")
                
                # Test full authentication
                auth_result = authenticate_user(db, email, password)
                print(f"  Full authentication: {'✅ SUCCESS' if auth_result else '❌ FAILED'}")
                
            except Exception as e:
                print(f"  ❌ Error during verification: {e}")
        
        print("\n" + "=" * 50)
        print("Testing common passwords:")
        
        # Test with common passwords
        common_passwords = ["password", "123456", "admin", "demo", "test"]
        for user in users:
            print(f"\nTesting user: {user.email}")
            for pwd in common_passwords:
                try:
                    is_valid = verify_password(pwd, user.hashed_password)
                    if is_valid:
                        print(f"  ✅ FOUND PASSWORD: '{pwd}' works for {user.email}")
                except:
                    pass
                    
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    test_login_debug()