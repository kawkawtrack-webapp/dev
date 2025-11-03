#!/usr/bin/env python3
"""
Test PostgreSQL connection and basic operations
"""

import sys
import os
from datetime import datetime

# Add the parent directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_connection():
    """Test basic database connection"""
    try:
        from db.database import engine
        from sqlalchemy import text
        
        print("Testing PostgreSQL connection...")
        
        # Test connection
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version()"))
            version = result.fetchone()[0]
            print(f"✅ Connected to PostgreSQL!")
            print(f"   Version: {version}")
            return True
            
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False

def test_tables():
    """Test table creation and basic operations"""
    try:
        from db.database import SessionLocal
        from models import User
        
        print("\nTesting database tables...")
        
        db = SessionLocal()
        
        # Test query
        user_count = db.query(User).count()
        print(f"✅ Tables accessible!")
        print(f"   Current user count: {user_count}")
        
        db.close()
        return True
        
    except Exception as e:
        print(f"❌ Table test failed: {e}")
        return False

def test_crud_operations():
    """Test basic CRUD operations"""
    try:
        from db.database import SessionLocal
        from models import User
        import bcrypt
        
        print("\nTesting CRUD operations...")
        
        db = SessionLocal()
        
        # Create a test user
        test_email = f"test_{datetime.now().strftime('%Y%m%d_%H%M%S')}@example.com"
        hashed_password = bcrypt.hashpw("testpass".encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        
        test_user = User(
            username=f"testuser_{datetime.now().strftime('%H%M%S')}",
            email=test_email,
            hashed_password=hashed_password,
            first_name="Test User CRUD",
        )
        
        # Create
        db.add(test_user)
        db.commit()
        db.refresh(test_user)
        print(f"✅ CREATE: User created with ID {test_user.id}")
        
        # Read
        found_user = db.query(User).filter(User.email == test_email).first()
        if found_user:
            print(f"✅ READ: User found - {found_user.username}")
        else:
            raise Exception("User not found after creation")
        
        # Update
        found_user.full_name = "Updated Test User"
        db.commit()
        print(f"✅ UPDATE: User updated")
        
        # Delete
        db.delete(found_user)
        db.commit()
        print(f"✅ DELETE: User deleted")
        
        db.close()
        return True
        
    except Exception as e:
        print(f"❌ CRUD test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("========================================")
    print("  PostgreSQL Integration Test")
    print("========================================")
    
    tests = [
        ("Database Connection", test_connection),
        ("Table Access", test_tables),
        ("CRUD Operations", test_crud_operations)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🧪 Running: {test_name}")
        if test_func():
            passed += 1
        else:
            print(f"❌ {test_name} failed!")
    
    print("\n========================================")
    print(f"  Test Results: {passed}/{total} passed")
    print("========================================")
    
    if passed == total:
        print("🎉 All tests passed! PostgreSQL integration is working correctly.")
        return True
    else:
        print("⚠️  Some tests failed. Please check the configuration.")
        return False

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)