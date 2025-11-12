#!/usr/bin/env python3
"""
Simple test for Cloud SQL connection via proxy
"""

import os
import sys
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent / "backend"))

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Load environment
load_dotenv()

def test_connection():
    """Test Cloud SQL connection via proxy"""
    
    # Get configuration
    db_user = os.getenv("CLOUD_SQL_DB_USER", "kkt_user")
    db_password = os.getenv("CLOUD_SQL_DB_PASSWORD", "a%4h()q^|}Jhg&8O")
    db_name = os.getenv("CLOUD_SQL_DB_NAME", "kktweb_app")
    proxy_port = os.getenv("CLOUD_SQL_PROXY_PORT", "5433")
    
    # Build connection string for proxy
    connection_string = f"postgresql://{db_user}:{db_password}@localhost:{proxy_port}/{db_name}"
    
    print("Testing Cloud SQL connection via proxy...")
    print(f"Connection: postgresql://{db_user}:***@localhost:{proxy_port}/{db_name}")
    
    try:
        # Create engine
        engine = create_engine(
            connection_string,
            connect_args={
                "connect_timeout": 10
            },
            pool_pre_ping=True
        )
        
        # Test connection
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version()"))
            version = result.scalar()
            print(f"SUCCESS: Connected to PostgreSQL")
            print(f"Version: {version}")
            
            # Test table count
            result = conn.execute(text("""
                SELECT count(*) FROM information_schema.tables 
                WHERE table_schema = 'public'
            """))
            table_count = result.fetchone()[0]
            print(f"Tables in public schema: {table_count}")
            
            return True
            
    except Exception as e:
        print(f"ERROR: Connection failed: {e}")
        return False

if __name__ == "__main__":
    success = test_connection()
    sys.exit(0 if success else 1)