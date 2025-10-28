#!/usr/bin/env python3
"""
Database and Authentication Verification Script
KawKaw Track Application
"""

import os
import sys
from pathlib import Path
import sqlite3
from datetime import datetime


# Color codes for terminal output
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


def print_success(text):
    """Print success message"""
    print(f"{Colors.GREEN}[OK] {text}{Colors.END}")


def print_error(text):
    """Print error message"""
    print(f"{Colors.RED}[ERROR] {text}{Colors.END}")


def print_warning(text):
    """Print warning message"""
    print(f"{Colors.YELLOW}[WARN] {text}{Colors.END}")


def print_info(text):
    """Print info message"""
    print(f"{Colors.BLUE}[INFO] {text}{Colors.END}")


def check_environment():
    """Check environment configuration"""
    print_header("Environment Configuration")

    # Check .env file
    if os.path.exists(".env"):
        print_success(".env file exists")
        with open(".env", "r") as f:
            for line in f:
                if line.strip() and not line.startswith("#"):
                    if "DATABASE_URL" in line:
                        print_info(f"  {line.strip()}")
                    if "SECRET_KEY" in line and "your-secret-key" in line.lower():
                        print_warning(
                            "  SECRET_KEY is using default value - change for production!"
                        )
    else:
        print_error(".env file not found")
        print_info("  Copy env.example to .env")
        return False

    return True


def check_database_files():
    """Check for database files"""
    print_header("Database Files")

    db_files = ["kawkaw_track.db", "backend/kawkaw_track.db", "backend/kkt_test.db"]

    found_files = []
    for db_file in db_files:
        if os.path.exists(db_file):
            size = os.path.getsize(db_file)
            print_success(f"{db_file} ({size:,} bytes)")
            found_files.append(db_file)
        else:
            print_info(f"{db_file} - Not found")

    return found_files


def check_database_schema(db_path):
    """Check database schema and tables"""
    print_header(f"Database Schema: {os.path.basename(db_path)}")

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Get all tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()

        if tables:
            print_success(f"Found {len(tables)} tables:")
            expected_tables = [
                "users",
                "badges",
                "meal_images",
                "user_health_metrics",
                "nutrition_goals",
                "daily_nutrition_summaries",
                "mood_tracking",
                "water_intake",
                "exercise_activities",
                "user_preferences",
                "user_badges",
                "meals",
                "food_items",
                "nutrition_data",
            ]

            table_names = [t[0] for t in tables]
            for table in expected_tables:
                if table in table_names:
                    print_success(f"  {table}")
                else:
                    print_error(f"  {table} - Missing!")

            # Check for extra tables
            for table in table_names:
                if table not in expected_tables:
                    print_info(f"  + {table} (additional table)")
        else:
            print_error("No tables found in database")
            return False

        conn.close()
        return True

    except Exception as e:
        print_error(f"Error checking database: {e}")
        return False


def check_users(db_path):
    """Check users in database"""
    print_header(f"Users Verification: {os.path.basename(db_path)}")

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Check if users table exists
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='users'"
        )
        if not cursor.fetchone():
            print_error("Users table does not exist")
            conn.close()
            return False

        # Get all users
        cursor.execute("SELECT COUNT(*) FROM users")
        user_count = cursor.fetchone()[0]

        if user_count > 0:
            print_success(f"Found {user_count} user(s) in database")

            # Get user details
            cursor.execute("""
                SELECT id, username, email, first_name, last_name,
                       is_active, is_verified, pdpa_consent, created_at
                FROM users
            """)
            users = cursor.fetchall()

            print(f"\n{Colors.BOLD}User Details:{Colors.END}")
            for user in users:
                (
                    user_id,
                    username,
                    email,
                    first_name,
                    last_name,
                    is_active,
                    is_verified,
                    pdpa_consent,
                    created_at,
                ) = user
                print(f"\n  {Colors.BOLD}User ID: {user_id}{Colors.END}")
                print(f"    Username: {username}")
                print(f"    Email: {email}")
                print(f"    Name: {first_name} {last_name}")
                print(f"    Active: {'YES' if is_active else 'NO'}")
                print(f"    Verified: {'YES' if is_verified else 'NO'}")
                print(f"    PDPA Consent: {'YES' if pdpa_consent else 'NO'}")
                print(f"    Created: {created_at}")
        else:
            print_warning("No users found in database")
            print_info("  Run: python backend/seed_users.py to create demo users")

        conn.close()
        return user_count > 0

    except Exception as e:
        print_error(f"Error checking users: {e}")
        return False


def check_auth_dependencies():
    """Check authentication dependencies"""
    print_header("Authentication Dependencies")

    required_packages = {
        "fastapi": "Web framework",
        "sqlalchemy": "ORM",
        "passlib": "Password hashing",
        "jose": "JWT tokens",
        "bcrypt": "Password hashing (bcrypt)",
        "python-dotenv": "Environment variables",
    }

    all_installed = True
    for package, description in required_packages.items():
        try:
            __import__(package.replace("-", "_"))
            print_success(f"{package} - {description}")
        except ImportError:
            print_error(f"{package} - NOT INSTALLED")
            all_installed = False

    return all_installed


def check_docker():
    """Check Docker configuration"""
    print_header("Docker Configuration")

    # Check docker-compose.yml
    if os.path.exists("docker-compose.yml"):
        print_success("docker-compose.yml exists")

        # Read and check services
        with open("docker-compose.yml", "r") as f:
            content = f.read()
            services = []
            if "postgres:" in content:
                services.append("PostgreSQL")
            if "pgadmin:" in content:
                services.append("pgAdmin")
            if "redis:" in content:
                services.append("Redis")

            if services:
                print_success(f"Services configured: {', '.join(services)}")
    else:
        print_warning("docker-compose.yml not found")

    # Check if Docker is running
    try:
        import subprocess

        result = subprocess.run(
            ["docker", "--version"], capture_output=True, text=True, timeout=5
        )
        if result.returncode == 0:
            print_success(f"Docker installed: {result.stdout.strip()}")

            # Check running containers
            result = subprocess.run(
                ["docker", "ps", "--filter", "name=kkt"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            if "kkt_postgres" in result.stdout:
                print_success("PostgreSQL container is running")
            else:
                print_info("PostgreSQL container not running")
                print_info("  Start with: docker-compose up -d")
        else:
            print_warning("Docker not running")
    except FileNotFoundError:
        print_warning("Docker not found in system PATH")
        print_info("  Install Docker Desktop or use SQLite database")
    except Exception as e:
        print_warning(f"Could not check Docker status: {e}")


def check_auth_files():
    """Check authentication related files"""
    print_header("Authentication Files")

    auth_files = {
        "backend/routers/auth.py": "Authentication routes",
        "backend/db/database.py": "Database connection",
        "backend/models.py": "Data models",
        "backend/config.py": "Configuration",
    }

    all_exist = True
    for file_path, description in auth_files.items():
        if os.path.exists(file_path):
            print_success(f"{file_path} - {description}")
        else:
            print_error(f"{file_path} - NOT FOUND")
            all_exist = False

    return all_exist


def test_password_hashing():
    """Test password hashing functionality"""
    print_header("Password Hashing Test")

    try:
        import bcrypt

        test_password = "test123"

        # Hash password
        hashed = bcrypt.hashpw(test_password.encode("utf-8"), bcrypt.gensalt())
        print_success("Password hashing works")

        # Verify password
        if bcrypt.checkpw(test_password.encode("utf-8"), hashed):
            print_success("Password verification works")
            return True
        else:
            print_error("Password verification failed")
            return False

    except Exception as e:
        print_error(f"Password hashing test failed: {e}")
        return False


def generate_summary(results):
    """Generate summary report"""
    print_header("Verification Summary")

    total_checks = len(results)
    passed_checks = sum(1 for r in results.values() if r)

    print(f"\n{Colors.BOLD}Total Checks: {total_checks}{Colors.END}")
    print(f"{Colors.GREEN}Passed: {passed_checks}{Colors.END}")
    print(f"{Colors.RED}Failed: {total_checks - passed_checks}{Colors.END}")

    if passed_checks == total_checks:
        print(
            f"\n{Colors.GREEN}{Colors.BOLD}[SUCCESS] ALL CHECKS PASSED - SYSTEM READY!{Colors.END}"
        )
        return True
    elif passed_checks >= total_checks * 0.7:
        print(
            f"\n{Colors.YELLOW}{Colors.BOLD}[PASS] MOST CHECKS PASSED - REVIEW WARNINGS{Colors.END}"
        )
        return True
    else:
        print(
            f"\n{Colors.RED}{Colors.BOLD}[FAIL] MULTIPLE CHECKS FAILED - REVIEW ERRORS{Colors.END}"
        )
        return False


def main():
    """Main verification routine"""
    print(f"{Colors.BOLD}{Colors.BLUE}")
    print("""
    ===================================================================
             KawKaw Track - Database & Auth Verification

      This script verifies database setup and authentication
      configuration for the KawKaw Track application.
    ===================================================================
    """)
    print(f"{Colors.END}")

    results = {}

    # Run checks
    results["environment"] = check_environment()

    db_files = check_database_files()
    results["database_files"] = len(db_files) > 0

    # Check each database file
    if db_files:
        # Use the backend database as primary
        primary_db = (
            "backend/kkt_test.db" if "backend/kkt_test.db" in db_files else db_files[0]
        )
        results["database_schema"] = check_database_schema(primary_db)
        results["users"] = check_users(primary_db)
    else:
        results["database_schema"] = False
        results["users"] = False
        print_warning("No database files found - run 'python backend/init_db.py'")

    results["auth_dependencies"] = check_auth_dependencies()
    results["auth_files"] = check_auth_files()
    results["password_hashing"] = test_password_hashing()

    # Docker is optional
    check_docker()

    # Generate summary
    success = generate_summary(results)

    # Print recommendations
    print_header("Recommendations")

    if not results.get("users", False):
        print_info("Create demo users: python backend/seed_users.py")

    if not results.get("database_files", False):
        print_info("Initialize database: python backend/init_db.py")

    print_info("Start backend server: cd backend && python main.py")
    print_info("View API docs: http://localhost:8000/docs")
    print_info("Test authentication with demo_user / demo123")

    print(
        f"\n{Colors.BOLD}For detailed report, see: DATABASE_SETUP_REPORT.md{Colors.END}\n"
    )

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
