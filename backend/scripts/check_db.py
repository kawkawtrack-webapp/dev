#!/usr/bin/env python3
"""
Database Check Script
Checks the database structure and contents
"""

import sqlite3
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def get_database_path():
    """Get database path from environment or use default"""
    database_url = os.getenv("DATABASE_URL", "sqlite:///./kawkaw_track.db")

    # Extract file path from SQLite URL
    if database_url.startswith("sqlite:///"):
        db_path = database_url.replace("sqlite:///./", "")
        db_path = database_url.replace("sqlite:///", "")
        if db_path.startswith("./"):
            db_path = db_path[2:]
    else:
        db_path = "kawkaw_track.db"

    return db_path


def check_database():
    """Check database structure and content"""
    db_path = get_database_path()

    print("=" * 70)
    print(f"Checking Database: {db_path}")
    print("=" * 70)
    print()

    if not os.path.exists(db_path):
        print(f"❌ ERROR: Database file '{db_path}' does not exist!")
        print()
        print("To create the database:")
        print("  python init_db.py")
        print("  python create_mock_users.py")
        return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Check tables
    print("=== DATABASE TABLES ===")
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()

    if tables:
        print(f"Found {len(tables)} tables:")
        for table in tables:
            print(f"  ✓ {table[0]}")
    else:
        print("  ❌ No tables found!")
    print()

    # Check users table schema
    print("=== USERS TABLE SCHEMA ===")
    try:
        cursor.execute("PRAGMA table_info(users)")
        columns = cursor.fetchall()
        print(f"Found {len(columns)} columns:")
        for col in columns:
            pk_marker = " [PRIMARY KEY]" if col[5] else ""
            notnull_marker = " [NOT NULL]" if col[3] else ""
            print(f"  • {col[1]:25} {col[2]:15}{notnull_marker}{pk_marker}")
    except Exception as e:
        print(f"  ❌ Error reading users table: {e}")
    print()

    # Check all users
    print("=== ALL USERS ===")
    try:
        cursor.execute("SELECT COUNT(*) FROM users")
        user_count = cursor.fetchone()[0]
        print(f"Total users in database: {user_count}")
        print()

        if user_count > 0:
            cursor.execute("""
                SELECT id, username, email, first_name, last_name,
                       is_active, is_verified, created_at
                FROM users
                ORDER BY id
            """)
            users = cursor.fetchall()

            for user in users:
                (
                    user_id,
                    username,
                    email,
                    first_name,
                    last_name,
                    is_active,
                    is_verified,
                    created_at,
                ) = user
                active_marker = "✓" if is_active else "✗"
                verified_marker = "✓" if is_verified else "✗"

                print(f"User {user_id}: {username}")
                print(f"  Email: {email}")
                print(f"  Name: {first_name} {last_name}")
                print(f"  Active: {active_marker}  Verified: {verified_marker}")
                print(f"  Created: {created_at}")
                print()
        else:
            print("No users found in database.")
            print("Run: python create_mock_users.py")

    except Exception as e:
        print(f"❌ Error reading users: {e}")
    print()

    # Check meals
    print("=== MEALS SUMMARY ===")
    try:
        cursor.execute("SELECT COUNT(*) FROM meals")
        meal_count = cursor.fetchone()[0]
        print(f"Total meals: {meal_count}")
    except Exception as e:
        print(f"Error reading meals: {e}")

    # Check badges
    try:
        cursor.execute("SELECT COUNT(*) FROM badges")
        badge_count = cursor.fetchone()[0]
        print(f"Total badges: {badge_count}")
    except Exception as e:
        print(f"Error reading badges: {e}")

    print()
    conn.close()

    print("=" * 70)
    print("✓ Database check complete!")
    print("=" * 70)
    print()


if __name__ == "__main__":
    try:
        check_database()
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback

        traceback.print_exc()
