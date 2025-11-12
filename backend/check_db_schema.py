#!/usr/bin/env python3
"""
Check database schema and test CRUD operations
"""

from sqlalchemy import create_engine, text, inspect
from config import DATABASE_URL

def check_database_schema():
    """Check the database schema"""
    try:
        engine = create_engine(DATABASE_URL)
        inspector = inspect(engine)
        
        # Get all tables
        tables = inspector.get_table_names()
        print("Tables in database:", tables)
        
        # Check table schemas
        for table in tables:
            print(f"\n{table} schema:")
            columns = inspector.get_columns(table)
            for col in columns:
                print(f"  {col['name']}: {col['type']}")
        
        return True
    except Exception as e:
        print(f"Error checking schema: {e}")
        return False

def test_crud_operations():
    """Test basic CRUD operations"""
    try:
        engine = create_engine(DATABASE_URL)
        
        # Test INSERT
        with engine.connect() as conn:
            # Check if test user exists
            result = conn.execute(text("SELECT COUNT(*) FROM users WHERE username = 'test_user'"))
            count = result.scalar()
            
            if count == 0:
                # Insert test user
                conn.execute(text("""
                    INSERT INTO users (username, email, hashed_password, created_at, updated_at)
                    VALUES ('test_user', 'test@example.com', 'hashed_password', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
                """))
                conn.commit()
                print("Test user created successfully")
            else:
                print("Test user already exists")
            
            # Test SELECT
            result = conn.execute(text("SELECT * FROM users WHERE username = 'test_user'"))
            user = result.fetchone()
            if user:
                print(f"SELECT test successful: Found user {user[1]} with email {user[2]}")
            
            # Test UPDATE
            conn.execute(text("""
                UPDATE users SET updated_at = CURRENT_TIMESTAMP WHERE username = 'test_user'
            """))
            conn.commit()
            print("UPDATE test successful")
            
            # Test DELETE (optional - comment out if you want to keep the test user)
            # conn.execute(text("DELETE FROM users WHERE username = 'test_user'"))
            # conn.commit()
            # print("DELETE test successful")
            
        return True
    except Exception as e:
        print(f"Error in CRUD operations: {e}")
        return False

if __name__ == "__main__":
    print("=== Database Schema Check ===")
    check_database_schema()
    
    print("\n=== CRUD Operations Test ===")
    test_crud_operations()