#!/usr/bin/env python3
"""
Debug password hashing issue
"""

from passlib.context import CryptContext
import sys

# Use the same password context as the auth service
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def test_password_hashing():
    """Test password hashing with different passwords"""
    test_passwords = [
        "test123",
        "password123", 
        "a",
        "short",
        "a" * 70,  # 70 characters
        "a" * 72,  # 72 characters (bcrypt limit)
        "a" * 75   # 75 characters (over limit)
    ]
    
    for password in test_passwords:
        print(f"\nTesting password: '{password}' (length: {len(password)})")
        try:
            # Test encoding
            password_bytes = password.encode('utf-8')
            print(f"  UTF-8 bytes length: {len(password_bytes)}")
            
            # Test hashing
            hashed = pwd_context.hash(password)
            print(f"  ✅ Hashing successful: {hashed[:50]}...")
            
            # Test verification
            verified = pwd_context.verify(password, hashed)
            print(f"  ✅ Verification: {verified}")
            
        except Exception as e:
            print(f"  ❌ Error: {e}")

if __name__ == "__main__":
    print("🔐 Password Hashing Debug Test")
    print("=" * 50)
    test_password_hashing()