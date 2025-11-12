#!/usr/bin/env python3
"""
Test Cloud SQL database operations
"""

import os
import sys
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent / "backend"))

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from models import Base, User
from utils.database import get_db
from datetime import datetime, timezone

# Load environment
load_dotenv()

def test_database_operations():
    """Test basic database operations"""
    
    print("Testing Cloud SQL database operations...")
    
    # Get configuration
    db_user = os.getenv("CLOUD_SQL_DB_USER", "kkt_user")
    db_password = os.getenv("CLOUD_SQL_DB_PASSWORD", "a%4h()q^|}Jhg&8O")
    db_name = os.getenv("CLOUD_SQL_DB_NAME", "kktweb_app")
    proxy_port = os.getenv("CLOUD_SQL_PROXY_PORT", "5433")
    
    # Build connection string for proxy
    connection_string = f"postgresql://{db_user}:{db_password}@localhost:{proxy_port}/{db_name}"
    
    try:
        # Create engine and session
        engine = create_engine(
            connection_string,
            connect_args={"connect_timeout": 10},
            pool_pre_ping=True
        )
        
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
        db = SessionLocal()
        
        print("1. Testing table creation...")
        # Create tables
        Base.metadata.create_all(bind=engine)
        print("   Tables created successfully")
        
        print("2. Testing user query...")
        # Query an existing user
        existing_user = db.query(User).first()
        if existing_user:
            print(f"   Found existing user: {existing_user.username} (ID: {existing_user.id})")
        else:
            print("   No existing users found, creating a test user...")
            # Create a test user
            test_user = User(
                username="testuser_cloudsql",
                email="test_cloudsql@example.com",
                first_name="Test",
                last_name="User",
                hashed_password="$2b$12$test_hash_here",
                created_at=datetime.now(timezone.utc)
            )
            
            db.add(test_user)
            db.commit()
            db.refresh(test_user)
            print(f"   Test user created with ID: {test_user.id}")
            existing_user = test_user
        
        print("3. Testing user update...")
        # Update the user's last login
        from datetime import datetime
        existing_user.last_login = datetime.now(timezone.utc)
        db.commit()
        print("   User updated successfully")
        
        print("4. Testing user count...")
        # Count users
        user_count = db.query(User).count()
        print(f"   Total users in database: {user_count}")
        
        print("5. Testing table count...")
        # Count tables
        result = db.execute(text("""
            SELECT count(*) FROM information_schema.tables 
            WHERE table_schema = 'public'
        """))
        table_count = result.fetchone()[0]
        print(f"   Tables in public schema: {table_count}")
        
        db.close()
        print("\nAll database operations completed successfully!")
        return True
        
    except Exception as e:
        print(f"ERROR: Database operation failed: {e}")
        if 'db' in locals():
            db.close()
        return False

if __name__ == "__main__":
    success = test_database_operations()
    sys.exit(0 if success else 1)