#!/usr/bin/env python3
"""
Test PostgreSQL database connection
"""

from sqlalchemy import create_engine, text
from config import DATABASE_URL

def test_postgres_connection():
    """Test connection to PostgreSQL database"""
    try:
        # Create engine
        engine = create_engine(DATABASE_URL)
        
        # Test connection
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version()"))
            version = result.scalar()
            print(f"✅ PostgreSQL Connection Successful: {version}")
            
            # Test pgvector extension
            result = conn.execute(text("""
                SELECT EXISTS (
                    SELECT 1 FROM pg_extension WHERE extname = 'pgvector'
                );
            """))
            has_pgvector = result.scalar()
            if has_pgvector:
                print("✅ pgvector extension is installed")
            else:
                print("❌ pgvector extension is not installed")
        
        return True
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False

if __name__ == "__main__":
    test_postgres_connection()