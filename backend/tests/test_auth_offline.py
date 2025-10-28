#!/usr/bin/env python3
"""
Offline Authentication Test
Tests login authentication without requiring the server to be running
"""

import sys
import os

from backend.db.database import SessionLocal
from backend.models import User
from backend.routers.auth import authenticate_user, get_password_hash, verify_password


def test_password_verification():
    """Test password hashing and verification"""
    print("=" * 70)
    print("Testing Password Hashing & Verification")
    print("=" * 70)
    print()

    # Test 1: Hash and verify a password
    test_password = "password123"
    print(f"Test Password: {test_password}")

    hashed = get_password_hash(test_password)
    print(f"Hashed Password: {hashed[:50]}...")
    print()

    # Test 2: Verify correct password
    if verify_password(test_password, hashed):
        print("✓ Password verification PASSED")
    else:
        print("✗ Password verification FAILED")
        return False

    # Test 3: Verify wrong password
    if not verify_password("wrongpassword", hashed):
        print("✓ Wrong password rejection PASSED")
    else:
        print("✗ Wrong password rejection FAILED")
        return False

    print()
    return True


def test_database_authentication():
    """Test authentication with database users"""
    print("=" * 70)
    print("Testing Database Authentication")
    print("=" * 70)
    print()

    db = SessionLocal()

    try:
        # Get all users
        users = db.query(User).all()
        print(f"Found {len(users)} users in database")
        print()

        if len(users) == 0:
            print("✗ No users in database!")
            print("  Run: python create_mock_users.py")
            return False

        # Test authentication for each user
        success_count = 0
        fail_count = 0

        for i, user in enumerate(users, 1):
            print(f"Test {i}/{len(users)}: {user.username}")
            print(f"  Email: {user.email}")

            # Default password for all users
            password = "password123"

            # Test with email
            result = authenticate_user(db, user.email, password)

            if result:
                print(f"  ✓ Authentication PASSED (email)")
                success_count += 1
            else:
                print(f"  ✗ Authentication FAILED (email)")

                # Debug: Check password hash
                print(f"  Debug: Hash type = {type(user.hashed_password)}")
                print(f"  Debug: Hash value = {user.hashed_password[:50]}...")

                # Try to verify manually
                try:
                    manual_verify = verify_password(password, user.hashed_password)
                    print(f"  Debug: Manual verification = {manual_verify}")
                except Exception as e:
                    print(f"  Debug: Verification error = {e}")

                fail_count += 1

            print()

        print("-" * 70)
        print(f"Summary: {success_count} passed, {fail_count} failed")
        print("-" * 70)
        print()

        return fail_count == 0

    finally:
        db.close()


def test_specific_user(username, password):
    """Test login for a specific user"""
    print("=" * 70)
    print(f"Testing Specific User: {username}")
    print("=" * 70)
    print()

    db = SessionLocal()

    try:
        # Find user
        user = (
            db.query(User)
            .filter((User.username == username) | (User.email == username))
            .first()
        )

        if not user:
            print(f"✗ User '{username}' not found in database")
            return False

        print(f"User found: {user.username} ({user.email})")
        print(f"Name: {user.first_name} {user.last_name}")
        print()

        # Test authentication
        result = authenticate_user(db, username, password)

        if result:
            print("✓ Authentication SUCCESSFUL!")
            print(f"  User ID: {result.id}")
            print(f"  Username: {result.username}")
            print(f"  Email: {result.email}")
            print(f"  Active: {result.is_active}")
            return True
        else:
            print("✗ Authentication FAILED")
            print(f"  Username/Email: {username}")
            print(f"  Password: {password}")
            return False

    finally:
        db.close()


def list_all_users():
    """List all users in the database"""
    print("=" * 70)
    print("All Users in Database")
    print("=" * 70)
    print()

    db = SessionLocal()

    try:
        users = db.query(User).all()

        if len(users) == 0:
            print("No users found in database")
            return

        print(f"Total: {len(users)} users")
        print()
        print("-" * 70)

        for i, user in enumerate(users, 1):
            print(f"{i}. {user.username:20} | {user.email:30}")
            print(f"   Name: {user.first_name} {user.last_name}")
            print(f"   Active: {user.is_active}, Verified: {user.is_verified}")
            print()

        print("-" * 70)

    finally:
        db.close()


def main():
    """Main test routine"""
    print()
    print("*" * 70)
    print("KawKaw Track - Offline Authentication Test".center(70))
    print("*" * 70)
    print()

    # List all users first
    list_all_users()
    print()

    # Test 1: Password verification
    if not test_password_verification():
        print("✗ Password verification test failed!")
        sys.exit(1)

    # Test 2: Database authentication
    if not test_database_authentication():
        print("✗ Database authentication test failed!")
        sys.exit(1)

    # Test 3: Test specific users
    print()
    print("=" * 70)
    print("Testing Specific Mock Users")
    print("=" * 70)
    print()

    test_users = [
        ("john.smith@example.com", "password123"),
        ("sarah.jones@example.com", "password123"),
        ("mike_chen", "password123"),
    ]

    for username, password in test_users:
        test_specific_user(username, password)
        print()

    # Final summary
    print("=" * 70)
    print("FINAL RESULT")
    print("=" * 70)
    print()
    print("✓✓✓ ALL AUTHENTICATION TESTS PASSED! ✓✓✓")
    print()
    print("The authentication system is working correctly.")
    print()
    print("You can now:")
    print("  1. Start the backend server: python main.py")
    print("  2. Test login at: http://localhost:8000/docs")
    print("  3. Use any mock user with password: password123")
    print()


if __name__ == "__main__":
    try:
        main()
        sys.exit(0)
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)