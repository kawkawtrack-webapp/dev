#!/usr/bin/env python3
"""
Simple Login Test Script
Tests basic login functionality without Unicode characters
"""

import sys
import os

from backend.db.database import SessionLocal
from backend.models import User
from backend.routers.auth import authenticate_user, get_password_hash, verify_password


def test_login():
    """Test login for all users"""
    print("\n" + "=" * 70)
    print("KawKaw Track - Simple Login Test")
    print("=" * 70)
    print()

    db = SessionLocal()

    try:
        # Get all users
        users = db.query(User).all()
        print(f"Found {len(users)} users in database\n")

        if len(users) == 0:
            print("[ERROR] No users found!")
            print("Run: python scripts/create_mock_users.py")
            return False

        print("Testing login for each user...")
        print("-" * 70)

        success_count = 0
        fail_count = 0

        # Test each user
        for i, user in enumerate(users, 1):
            username = user.email
            password = "password123"

            print(f"\n[{i}/{len(users)}] Testing: {user.username}")
            print(f"    Email: {username}")

            # Attempt authentication
            result = authenticate_user(db, username, password)

            if result:
                print(f"    [OK] Login successful")
                print(f"    User ID: {result.id}")
                print(f"    Name: {result.first_name} {result.last_name}")
                print(f"    Active: {result.is_active}")
                success_count += 1
            else:
                print(f"    [FAIL] Login failed")
                fail_count += 1

        # Summary
        print("\n" + "=" * 70)
        print("Test Summary")
        print("=" * 70)
        print(f"\nTotal Users: {len(users)}")
        print(f"Successful Logins: {success_count}")
        print(f"Failed Logins: {fail_count}")

        if fail_count == 0:
            print("\n[SUCCESS] All login tests passed!")
            print("\nYou can login with:")
            print("  Email: john.smith@example.com")
            print("  Password: password123")
            return True
        else:
            print("\n[WARNING] Some login tests failed")
            return False

    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback

        traceback.print_exc()
        return False
    finally:
        db.close()


def test_password_functions():
    """Test password hashing functions"""
    print("\n" + "=" * 70)
    print("Testing Password Functions")
    print("=" * 70)
    print()

    try:
        # Test password hashing
        test_password = "test123"
        print(f"Test password: {test_password}")

        # Hash the password
        hashed = get_password_hash(test_password)
        print(f"Hashed: {hashed[:50]}...")

        # Verify correct password
        if verify_password(test_password, hashed):
            print("[OK] Correct password verified")
        else:
            print("[FAIL] Password verification failed")
            return False

        # Verify wrong password
        if not verify_password("wrongpassword", hashed):
            print("[OK] Wrong password rejected")
        else:
            print("[FAIL] Wrong password accepted")
            return False

        print("\n[SUCCESS] Password functions working correctly")
        return True

    except Exception as e:
        print(f"[ERROR] {e}")
        return False


def test_specific_user():
    """Test login for a specific user"""
    print("\n" + "=" * 70)
    print("Testing Specific User Login")
    print("=" * 70)
    print()

    db = SessionLocal()

    try:
        # Test with john_smith
        email = "john.smith@example.com"
        password = "password123"

        print(f"Testing login with:")
        print(f"  Email: {email}")
        print(f"  Password: {password}")
        print()

        result = authenticate_user(db, email, password)

        if result:
            print("[OK] Login successful!")
            print(f"  User ID: {result.id}")
            print(f"  Username: {result.username}")
            print(f"  Email: {result.email}")
            print(f"  Name: {result.first_name} {result.last_name}")
            print(f"  Active: {result.is_active}")
            print(f"  Verified: {result.is_verified}")
            return True
        else:
            print("[FAIL] Login failed")
            return False

    except Exception as e:
        print(f"[ERROR] {e}")
        return False
    finally:
        db.close()


def main():
    """Main test routine"""
    print("\n" + "*" * 70)
    print("KawKaw Track - Complete Login Test Suite")
    print("*" * 70)

    results = []

    # Test 1: Password functions
    print("\n[1/3] Testing password functions...")
    results.append(("Password Functions", test_password_functions()))

    # Test 2: Specific user
    print("\n[2/3] Testing specific user login...")
    results.append(("Specific User", test_specific_user()))

    # Test 3: All users
    print("\n[3/3] Testing all users...")
    results.append(("All Users", test_login()))

    # Final summary
    print("\n" + "=" * 70)
    print("FINAL RESULTS")
    print("=" * 70)
    print()

    for test_name, passed in results:
        status = "[PASS]" if passed else "[FAIL]"
        print(f"{status} {test_name}")

    total = len(results)
    passed = sum(1 for _, p in results if p)

    print()
    print(f"Total Tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {total - passed}")

    if passed == total:
        print("\n" + "=" * 70)
        print("[SUCCESS] ALL TESTS PASSED - LOGIN SYSTEM WORKING!")
        print("=" * 70)
        print()
        print("Quick Start:")
        print("  1. Start backend: cd backend && python main.py")
        print("  2. Go to: http://localhost:8000/docs")
        print("  3. Try /auth/token endpoint")
        print("  4. Login with: john.smith@example.com / password123")
        print()
        return 0
    else:
        print("\n[WARNING] Some tests failed")
        return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)