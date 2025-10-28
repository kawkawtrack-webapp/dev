import os
import sys
import json
from pathlib import Path

# Add project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from backend.db.database import get_db
from backend.models import User

def extract_test_users():
    """
    Extracts user credentials from the database and generates a test-users.json file
    for Playwright authentication tests.
    """
    db_generator = get_db()
    db = next(db_generator)
    
    try:
        # Query all active users from the database
        users = db.query(User).filter(User.is_active == True).all()
        
        # Extract email and password information
        # Note: We can't extract the actual password since it's hashed,
        # so we'll use the known passwords from the seed data
        test_users = []
        
        # Map of known users and their passwords (from seed_users.py)
        known_passwords = {
            "james.kumar@example.com": "securepassword123",
            "jane.d@example.com": "password456"
        }
        
        for user in users:
            if user.email in known_passwords:
                test_users.append({
                    "email": user.email,
                    "password": known_passwords[user.email],
                    "username": user.username,
                    "first_name": user.first_name,
                    "last_name": user.last_name
                })
        
        # Write to test-users.json in the e2e tests directory
        output_path = Path(__file__).parent.parent.parent / "tests" / "e2e" / "test-users.json"
        
        with open(output_path, 'w') as f:
            json.dump(test_users, f, indent=2)
        
        print(f"Successfully extracted {len(test_users)} test users to {output_path}")
        print("Test users:")
        for user in test_users:
            print(f"  - {user['email']} ({user['username']})")
        
        return test_users
        
    except Exception as e:
        print(f"Error extracting test users: {e}")
        return []
    finally:
        db.close()

if __name__ == "__main__":
    extract_test_users()