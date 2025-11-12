#!/usr/bin/env python3
"""
Test script to verify JWT configuration
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import jwt
from datetime import datetime, timedelta

# Load environment variables from backend/.env
backend_env_path = Path(__file__).parent / "backend" / ".env"
if backend_env_path.exists():
    load_dotenv(backend_env_path)
    print(f"[OK] Loaded environment from {backend_env_path}")

# Get JWT configuration
JWT_SECRET = os.getenv("JWT_SECRET") or os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
JWT_EXPIRES_IN = os.getenv("JWT_EXPIRES_IN", "24h")

if JWT_SECRET:
    print(f"[OK] Loaded JWT secret: {JWT_SECRET[:10]}...")
else:
    print("[ERROR] No JWT secret found in environment")
    sys.exit(1)

print(f"[INFO] Using algorithm: {ALGORITHM}")
print(f"[INFO] Token expires in: {JWT_EXPIRES_IN}")

def test_jwt_token_creation():
    """Test JWT token creation"""
    print("\n[TEST] Testing JWT token creation...")
    
    try:
        # Create test payload
        payload = {
            "sub": "test@example.com",
            "name": "Test User",
            "role": "user"
        }
        
        # Create token
        token = jwt.encode(payload, JWT_SECRET, algorithm=ALGORITHM)
        print(f"[SUCCESS] Token created successfully")
        print(f"Token (first 50 chars): {token[:50]}...")
        
        return token
        
    except Exception as e:
        print(f"[ERROR] Failed to create token: {e}")
        return None

def test_jwt_token_verification(token):
    """Test JWT token verification"""
    print("\n[TEST] Testing JWT token verification...")
    
    try:
        # Verify token
        decoded = jwt.decode(token, JWT_SECRET, algorithms=[ALGORITHM])
        print(f"[SUCCESS] Token verified successfully")
        print(f"Decoded payload: {decoded}")
        
        # Check if payload matches expected
        if decoded.get("sub") == "test@example.com":
            print("[OK] Payload content verified")
        else:
            print("[ERROR] Payload content mismatch")
            
    except jwt.ExpiredSignatureError:
        print("[ERROR] Token has expired")
    except jwt.InvalidTokenError as e:
        print(f"[ERROR] Invalid token: {e}")
    except Exception as e:
        print(f"[ERROR] Unexpected error during verification: {e}")

def test_jwt_token_expiration():
    """Test JWT token expiration"""
    print("\n[TEST] Testing JWT token expiration...")
    
    try:
        # Create token with very short expiration (1 second)
        payload = {
            "sub": "expire_test@example.com",
            "exp": datetime.utcnow() + timedelta(seconds=1)
        }
        
        token = jwt.encode(payload, JWT_SECRET, algorithm=ALGORITHM)
        print("[OK] Created token with 1 second expiration")
        
        # Wait 2 seconds
        import time
        time.sleep(2)
        
        # Try to verify expired token
        try:
            decoded = jwt.decode(token, JWT_SECRET, algorithms=[ALGORITHM])
            print("[ERROR] Token should have expired but didn't")
        except jwt.ExpiredSignatureError:
            print("[SUCCESS] Token correctly expired")
            
    except Exception as e:
        print(f"[ERROR] Error in expiration test: {e}")

def test_jwt_invalid_secret():
    """Test JWT token with invalid secret"""
    print("\n[TEST] Testing JWT token with invalid secret...")
    
    try:
        # Create token with correct secret
        payload = {"sub": "invalid_secret_test@example.com"}
        token = jwt.encode(payload, JWT_SECRET, algorithm=ALGORITHM)
        
        # Try to verify with wrong secret
        try:
            decoded = jwt.decode(token, "wrong_secret", algorithms=[ALGORITHM])
            print("[ERROR] Token should have failed verification with wrong secret")
        except jwt.InvalidTokenError:
            print("[SUCCESS] Token correctly rejected with wrong secret")
            
    except Exception as e:
        print(f"[ERROR] Error in invalid secret test: {e}")

if __name__ == "__main__":
    print("JWT Configuration Test")
    print("=" * 50)
    
    # Test token creation
    token = test_jwt_token_creation()
    
    if token:
        # Test token verification
        test_jwt_token_verification(token)
        
        # Test token expiration
        test_jwt_token_expiration()
        
        # Test invalid secret
        test_jwt_invalid_secret()
        
        print("\n" + "=" * 50)
        print("[COMPLETE] JWT configuration tests completed")
    else:
        print("\n" + "=" * 50)
        print("[FAILED] Could not complete JWT tests due to token creation failure")