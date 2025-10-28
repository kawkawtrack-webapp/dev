#!/usr/bin/env python3
"""
Test Login Script
Tests authentication for all users in the database
"""

import sys
import requests
from backend.db.database import SessionLocal
from backend.models import User


def test_login(username, password, base_url="http://localhost:8000"):
    """Test login for a user"""
    try:
        # Prepare login data
        login_data = {"username": username, "password": password}

        # Send POST request to login endpoint
        response = requests.post(
            f"{base_url}/auth/token",
            data=login_data,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )

        if response.status_code == 200:
            token_data = response.json()
            return True, token_data.get("access_token"), None
        else:
            return False, None, response.json().get("detail", "Unknown error")

    except requests.ConnectionError:
        return False, None, "Server not running (Connection refused)"
    except Exception as e:
        return False, None, str(e)


def test_protected_endpoint(token, base_url="http://localhost:8000"):
    """Test accessing protected endpoint with token"""
    try:
        headers = {"Authorization": f"Bearer {token}"}

        response = requests.get(f"{base_url}/auth/profile", headers=headers)

        if response.status_code == 200:
            profile = response.json()
            return True, profile, None
        else:
            return False, None, response.json().get("detail", "Unknown error")

    except Exception as e:
        return False, None, str(e)


def main():
    """Main test routine"""
    print("=" * 80)
    print("KawKaw Track - Login Authentication Test".center(80))
    print("=" * 80)
    print()

    # Check if server is running
    base_url = "http://localhost:8000"
    try:
        ping_response = requests.get(f"{base_url}/ping", timeout=2)
        if ping_response.status_code == 200:
            print("✓ Server is running")
            print()
        else:
            print("✗ Server responded but not healthy")
    except requests.ConnectionError:
        print("✗ ERROR: Backend server is not running!")
        print()
        print("Please start the server first:")
        print("  cd backend")
        print("  python main.py")
        print()
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error checking server: {e}")
        sys.exit(1)

    # Get all users from database
    db = SessionLocal()
    try:
        users = db.query(User).all()
        print(f"Found {len(users)} users in database")
        print()
    finally:
        db.close()

    if len(users) == 0:
        print("No users found in database!")
        print("Run: python create_mock_users.py")
        sys.exit(1)

    # Test login for each user
    print("-" * 80)
    print("Testing Login for All Users".center(80))
    print("-" * 80)
    print()

    success_count = 0
    fail_count = 0

    for i, user in enumerate(users, 1):
        username = user.email  # Use email for login
        password = "password123"  # Default password for all users

        # Special case for demo_user
        if user.username == "demo_user":
            password = "demo123"

        print(f"Test {i}/{len(users)}: {user.username} ({username})")

        # Test login
        success, token, error = test_login(username, password, base_url)

        if success:
            print(f"  ✓ Login successful")
            print(f"  ✓ Token: {token[:30]}...")

            # Test protected endpoint
            profile_success, profile, profile_error = test_protected_endpoint(
                token, base_url
            )

            if profile_success:
                print(
                    f"  ✓ Profile retrieved: {profile['first_name']} {profile['last_name']}"
                )
                print(f"  ✓ Email: {profile['email']}")
                success_count += 1
            else:
                print(f"  ✗ Failed to get profile: {profile_error}")
                fail_count += 1
        else:
            print(f"  ✗ Login failed: {error}")
            fail_count += 1

        print()

    # Summary
    print("=" * 80)
    print("Test Summary".center(80))
    print("=" * 80)
    print()
    print(f"Total Tests: {len(users)}")
    print(f"✓ Passed: {success_count}")
    print(f"✗ Failed: {fail_count}")
    print()

    if fail_count == 0:
        print("✓✓✓ ALL TESTS PASSED - Authentication is working perfectly! ✓✓✓")
        print()
        sys.exit(0)
    elif success_count > 0:
        print("⚠ Some tests failed - review errors above")
        print()
        sys.exit(1)
    else:
        print("✗✗✗ ALL TESTS FAILED - Authentication system has issues! ✗✗✗")
        print()
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)