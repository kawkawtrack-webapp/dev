#!/usr/bin/env python3
"""
Authentication Flow Test Script
Tests the complete authentication flow for KawKaw Track application
"""

import sys
import time
from datetime import datetime


# Color codes for output
class Colors:
    GREEN = "\033[92m"
    RED = "\033[91m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    BOLD = "\033[1m"
    END = "\033[0m"


def print_header(text):
    """Print section header"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{text.center(70)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 70}{Colors.END}\n")


def print_test(text):
    """Print test description"""
    print(f"{Colors.BLUE}[TEST] {text}{Colors.END}")


def print_success(text):
    """Print success message"""
    print(f"{Colors.GREEN}  [OK] {text}{Colors.END}")


def print_error(text):
    """Print error message"""
    print(f"{Colors.RED}  [FAIL] {text}{Colors.END}")


def print_info(text):
    """Print info message"""
    print(f"  {text}")


def test_imports():
    """Test if required modules can be imported"""
    print_header("Module Import Tests")

    modules = [
        ("bcrypt", "Password hashing"),
        ("jose", "JWT token handling"),
        ("sqlalchemy", "Database ORM"),
        ("fastapi", "Web framework"),
        ("passlib.hash", "Password utilities"),
    ]

    all_passed = True
    for module_name, description in modules:
        print_test(f"Import {module_name} - {description}")
        try:
            if "." in module_name:
                parts = module_name.split(".")
                module = __import__(module_name, fromlist=[parts[-1]])
            else:
                module = __import__(module_name)
            print_success(f"Successfully imported {module_name}")
        except ImportError as e:
            print_error(f"Failed to import {module_name}: {e}")
            all_passed = False

    return all_passed


def test_password_hashing():
    """Test password hashing and verification"""
    print_header("Password Hashing Tests")

    try:
        import bcrypt

        # Test 1: Hash generation
        print_test("Generate password hash")
        test_password = "test_password_123"
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(test_password.encode("utf-8"), salt)
        print_success(f"Hash generated: {hashed[:30]}...")

        # Test 2: Correct password verification
        print_test("Verify correct password")
        if bcrypt.checkpw(test_password.encode("utf-8"), hashed):
            print_success("Correct password verified successfully")
        else:
            print_error("Failed to verify correct password")
            return False

        # Test 3: Incorrect password rejection
        print_test("Reject incorrect password")
        if not bcrypt.checkpw("wrong_password".encode("utf-8"), hashed):
            print_success("Incorrect password rejected successfully")
        else:
            print_error("Failed to reject incorrect password")
            return False

        # Test 4: Multiple hashes are different
        print_test("Verify hash uniqueness")
        hash2 = bcrypt.hashpw(test_password.encode("utf-8"), bcrypt.gensalt())
        if hashed != hash2:
            print_success("Each hash is unique (salted)")
        else:
            print_error("Hashes are identical (no salt?)")
            return False

        return True

    except Exception as e:
        print_error(f"Password hashing test failed: {e}")
        return False


def test_jwt_tokens():
    """Test JWT token generation and validation"""
    print_header("JWT Token Tests")

    try:
        from jose import jwt
        from datetime import datetime, timedelta

        SECRET_KEY = "test_secret_key_12345"
        ALGORITHM = "HS256"

        # Test 1: Token generation
        print_test("Generate JWT token")
        payload = {
            "sub": "test_user",
            "exp": datetime.utcnow() + timedelta(minutes=30),
            "iat": datetime.utcnow(),
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
        print_success(f"Token generated: {token[:30]}...")

        # Test 2: Token decoding
        print_test("Decode JWT token")
        decoded = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        if decoded["sub"] == "test_user":
            print_success(f"Token decoded successfully: user={decoded['sub']}")
        else:
            print_error("Token decoded but data mismatch")
            return False

        # Test 3: Invalid token rejection
        print_test("Reject invalid token")
        try:
            jwt.decode("invalid.token.here", SECRET_KEY, algorithms=[ALGORITHM])
            print_error("Invalid token was accepted")
            return False
        except Exception:
            print_success("Invalid token rejected successfully")

        # Test 4: Wrong secret rejection
        print_test("Reject token with wrong secret")
        try:
            jwt.decode(token, "wrong_secret_key", algorithms=[ALGORITHM])
            print_error("Token with wrong secret was accepted")
            return False
        except Exception:
            print_success("Token with wrong secret rejected")

        # Test 5: Expired token
        print_test("Reject expired token")
        expired_payload = {
            "sub": "test_user",
            "exp": datetime.utcnow() - timedelta(minutes=1),
            "iat": datetime.utcnow() - timedelta(minutes=31),
        }
        expired_token = jwt.encode(expired_payload, SECRET_KEY, algorithm=ALGORITHM)
        try:
            jwt.decode(expired_token, SECRET_KEY, algorithms=[ALGORITHM])
            print_error("Expired token was accepted")
            return False
        except Exception:
            print_success("Expired token rejected successfully")

        return True

    except Exception as e:
        print_error(f"JWT token test failed: {e}")
        return False


def test_database_connection():
    """Test database connection and user queries"""
    print_header("Database Connection Tests")

    try:
        import sqlite3
        import os

        # Find database file
        db_paths = ["backend/kkt_test.db", "backend/kawkaw_track.db", "kawkaw_track.db"]

        db_path = None
        for path in db_paths:
            if os.path.exists(path):
                db_path = path
                break

        if not db_path:
            print_error("No database file found")
            return False

        print_test(f"Connect to database: {db_path}")
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        print_success("Database connection successful")

        # Test 1: Query users table
        print_test("Query users table")
        cursor.execute("SELECT COUNT(*) FROM users")
        count = cursor.fetchone()[0]
        print_success(f"Found {count} users in database")

        # Test 2: Check demo user exists
        print_test("Check demo user exists")
        cursor.execute("""
            SELECT username, email, hashed_password, is_active
            FROM users
            WHERE username = 'demo_user'
        """)
        demo_user = cursor.fetchone()

        if demo_user:
            username, email, hashed_pwd, is_active = demo_user
            print_success(f"Demo user found: {username} ({email})")
            print_info(f"  Active: {bool(is_active)}")
            print_info(f"  Password hash: {hashed_pwd[:30]}...")
        else:
            print_error("Demo user not found")
            conn.close()
            return False

        # Test 3: Check table structure
        print_test("Verify users table structure")
        cursor.execute("PRAGMA table_info(users)")
        columns = cursor.fetchall()
        required_columns = [
            "username",
            "email",
            "hashed_password",
            "is_active",
            "pdpa_consent",
        ]
        column_names = [col[1] for col in columns]

        missing = [col for col in required_columns if col not in column_names]
        if not missing:
            print_success("All required columns present")
        else:
            print_error(f"Missing columns: {missing}")
            conn.close()
            return False

        conn.close()
        return True

    except Exception as e:
        print_error(f"Database test failed: {e}")
        return False


def test_auth_functions():
    """Test authentication helper functions"""
    print_header("Authentication Function Tests")

    try:
        # Import from actual auth module
        import sys
        import os

        sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

        from routers.auth import get_password_hash, verify_password, create_access_token
        from datetime import timedelta

        # Test 1: Password hashing function
        print_test("Test get_password_hash()")
        password = "test_password_123"
        hashed = get_password_hash(password)
        print_success(f"Password hashed: {hashed[:30]}...")

        # Test 2: Password verification function
        print_test("Test verify_password() with correct password")
        if verify_password(password, hashed):
            print_success("Correct password verified")
        else:
            print_error("Failed to verify correct password")
            return False

        print_test("Test verify_password() with wrong password")
        if not verify_password("wrong_password", hashed):
            print_success("Wrong password rejected")
        else:
            print_error("Wrong password was accepted")
            return False

        # Test 3: Token creation function
        print_test("Test create_access_token()")
        token = create_access_token(
            data={"sub": "test_user"}, expires_delta=timedelta(minutes=30)
        )
        print_success(f"Token created: {token[:30]}...")

        # Verify token structure
        if token.count(".") == 2:  # JWT has 3 parts separated by dots
            print_success("Token has correct JWT structure")
        else:
            print_error("Token structure is invalid")
            return False

        return True

    except ImportError as e:
        print_error(f"Could not import auth functions: {e}")
        print_info("  Make sure backend/routers/auth.py exists")
        return False
    except Exception as e:
        print_error(f"Authentication function test failed: {e}")
        return False


def test_demo_user_login():
    """Test demo user can authenticate"""
    print_header("Demo User Authentication Test")

    try:
        import sys
        import os

        sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

        from db.database import SessionLocal
        from routers.auth import authenticate_user

        print_test("Authenticate demo user")

        db = SessionLocal()
        try:
            # Test with email
            user = authenticate_user(db, "demo@kkt.com", "demo123")
            if user:
                print_success(f"Demo user authenticated successfully: {user.username}")
                print_info(f"  User ID: {user.id}")
                print_info(f"  Email: {user.email}")
                print_info(f"  Active: {user.is_active}")
            else:
                print_error("Demo user authentication failed")
                return False

            # Test with username
            print_test("Authenticate with username")
            user = authenticate_user(db, "demo_user", "demo123")
            if user:
                print_success("Demo user authenticated with username")
            else:
                print_error("Username authentication failed")
                return False

            # Test wrong password
            print_test("Reject wrong password")
            user = authenticate_user(db, "demo_user", "wrong_password")
            if not user:
                print_success("Wrong password rejected")
            else:
                print_error("Wrong password was accepted")
                return False

            return True

        finally:
            db.close()

    except Exception as e:
        print_error(f"Demo user login test failed: {e}")
        import traceback

        print_info(f"  {traceback.format_exc()}")
        return False


def test_pdpa_compliance():
    """Test PDPA compliance features"""
    print_header("PDPA Compliance Tests")

    try:
        import sqlite3
        import os

        db_path = None
        for path in [
            "backend/kkt_test.db",
            "backend/kawkaw_track.db",
            "kawkaw_track.db",
        ]:
            if os.path.exists(path):
                db_path = path
                break

        if not db_path:
            print_error("Database not found")
            return False

        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Test 1: PDPA fields exist
        print_test("Verify PDPA fields in users table")
        cursor.execute("PRAGMA table_info(users)")
        columns = [col[1] for col in cursor.fetchall()]

        pdpa_fields = [
            "pdpa_consent",
            "pdpa_consent_date",
            "marketing_consent",
            "data_processing_consent",
        ]
        missing = [field for field in pdpa_fields if field not in columns]

        if not missing:
            print_success("All PDPA fields present")
        else:
            print_error(f"Missing PDPA fields: {missing}")
            conn.close()
            return False

        # Test 2: Check PDPA consent status
        print_test("Check user PDPA consent status")
        cursor.execute("""
            SELECT username, pdpa_consent, marketing_consent, data_processing_consent
            FROM users
        """)
        users = cursor.fetchall()

        for username, pdpa, marketing, processing in users:
            status = "YES" if pdpa else "NO"
            print_info(
                f"  {username}: PDPA={status}, Marketing={marketing}, Processing={processing}"
            )

        print_success("PDPA consent data retrieved")

        conn.close()
        return True

    except Exception as e:
        print_error(f"PDPA compliance test failed: {e}")
        return False


def generate_summary(results):
    """Generate summary report"""
    print_header("Test Summary Report")

    total_tests = len(results)
    passed_tests = sum(1 for r in results.values() if r)
    failed_tests = total_tests - passed_tests

    print(f"{Colors.BOLD}Total Test Suites: {total_tests}{Colors.END}")
    print(f"{Colors.GREEN}Passed: {passed_tests}{Colors.END}")
    print(f"{Colors.RED}Failed: {failed_tests}{Colors.END}")

    print(f"\n{Colors.BOLD}Detailed Results:{Colors.END}")
    for test_name, result in results.items():
        status = (
            f"{Colors.GREEN}✓ PASS{Colors.END}"
            if result
            else f"{Colors.RED}✗ FAIL{Colors.END}"
        )
        print(f"  {test_name.replace('_', ' ').title()}: {status}")

    print(f"\n{Colors.BOLD}Overall Status:{Colors.END}")
    if passed_tests == total_tests:
        print(
            f"{Colors.GREEN}{Colors.BOLD}[SUCCESS] ALL TESTS PASSED - AUTHENTICATION SYSTEM READY!{Colors.END}"
        )
        return True
    elif passed_tests >= total_tests * 0.7:
        print(
            f"{Colors.YELLOW}{Colors.BOLD}[PASS] MOST TESTS PASSED - REVIEW FAILURES{Colors.END}"
        )
        return True
    else:
        print(
            f"{Colors.RED}{Colors.BOLD}[FAIL] MULTIPLE TESTS FAILED - SYSTEM NOT READY{Colors.END}"
        )
        return False


def main():
    """Main test routine"""
    print(f"{Colors.BOLD}{Colors.BLUE}")
    print("""
    ===================================================================
              KawKaw Track - Authentication Flow Tests

      Comprehensive testing of authentication system components
    ===================================================================
    """)
    print(f"{Colors.END}")
    print(f"Test Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    results = {}

    # Run all test suites
    results["imports"] = test_imports()
    results["password_hashing"] = test_password_hashing()
    results["jwt_tokens"] = test_jwt_tokens()
    results["database_connection"] = test_database_connection()
    results["pdpa_compliance"] = test_pdpa_compliance()
    results["auth_functions"] = test_auth_functions()
    results["demo_user_login"] = test_demo_user_login()

    # Generate summary
    success = generate_summary(results)

    # Print recommendations
    print_header("Recommendations")
    print_info("[+] Test authentication via API:")
    print_info("  1. Start server: cd backend && python main.py")
    print_info("  2. Visit: http://localhost:8000/docs")
    print_info("  3. Try /auth/token endpoint with demo_user / demo123")
    print_info("")
    print_info("[+] View detailed documentation:")
    print_info("  See DATABASE_SETUP_REPORT.md for complete setup guide")
    print()

    print(f"Test Completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
