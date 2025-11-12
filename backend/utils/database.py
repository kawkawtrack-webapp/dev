"""Database configuration and connection pooling utilities"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
import os
from config import DATABASE_URL

# Database configuration
DB_POOL_SIZE = 20  # Maximum number of connections in pool
DB_MAX_OVERFLOW = 10  # Maximum number of connections that can overflow
DB_POOL_TIMEOUT = 30  # Timeout in seconds for getting connection from pool
DB_POOL_RECYCLE = 3600  # Recycle connections after 1 hour (in seconds)

# Create engine with connection pooling
# Check if using SQLite to use appropriate pool settings
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        DATABASE_URL,
        poolclass=StaticPool,
        connect_args={
            "check_same_thread": False,
        },
        pool_pre_ping=True,
        echo=os.getenv("DB_ECHO", "false").lower() == "true"
    )
else:
    # For PostgreSQL and other databases
    from sqlalchemy.pool import QueuePool
    engine = create_engine(
        DATABASE_URL,
        poolclass=QueuePool,
        pool_size=DB_POOL_SIZE,
        max_overflow=DB_MAX_OVERFLOW,
        pool_timeout=DB_POOL_TIMEOUT,
        pool_recycle=DB_POOL_RECYCLE,
        pool_pre_ping=True,
        echo=os.getenv("DB_ECHO", "false").lower() == "true"
    )

# Create session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    """Get database session with proper connection management"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_db_connection():
    """Test database connection"""
    try:
        from sqlalchemy import text
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1")).fetchone()
            if result and result[0] == 1:
                return True
            return False
    except Exception as e:
        print(f"Database connection test failed: {str(e)}")
        return False

def get_db_info():
    """Get database connection information for debugging"""
    return {
        "url": DATABASE_URL,
        "pool_size": DB_POOL_SIZE,
        "max_overflow": DB_MAX_OVERFLOW,
        "pool_timeout": DB_POOL_TIMEOUT,
        "pool_recycle": DB_POOL_RECYCLE,
        "echo": os.getenv("DB_ECHO", "false").lower() == "true"
    }