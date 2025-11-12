"""
Configuration settings for KawKawTrack Application

This module loads configuration from environment variables and supports
both local PostgreSQL and Cloud SQL configurations.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
# First try to load from parent directory (project root)
parent_env = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
if os.path.exists(parent_env):
    load_dotenv(parent_env)
else:
    load_dotenv()

# JWT Configuration
SECRET_KEY = os.getenv("JWT_SECRET", os.getenv("SECRET_KEY", "kkt-backend-secret-key-169457696"))
ALGORITHM = os.getenv("ALGORITHM", "HS256")
JWT_EXPIRES_IN = os.getenv("JWT_EXPIRES_IN", "24h")

# Database Type Configuration
DB_TYPE = os.getenv("DB_TYPE", "sqlite").lower()

# Database Configuration based on DB_TYPE
def get_database_config():
    """
    Get database configuration based on DB_TYPE environment variable.
    
    Returns:
        dict: Database configuration including URL and connection settings
    """
    db_type = os.getenv("DB_TYPE", "sqlite").lower()
    if db_type == "cloudsql":
        # Import Cloud SQL configuration
        try:
            import config_cloudsql
            
            return {
                "url": config_cloudsql.CLOUD_SQL_DATABASE_URL,
                "pool_config": config_cloudsql.CLOUD_SQL_CONNECTION_POOL_CONFIG,
                "connection_args": config_cloudsql.CLOUD_SQL_CONNECTION_ARGS,
                "type": "cloudsql",
                "connection_method": config_cloudsql.get_connection_method()
            }
        except ImportError as e:
            print(f"Warning: Could not import Cloud SQL config: {e}")
            print("Falling back to local PostgreSQL configuration")
            db_type = "postgresql"
    
    if db_type == "postgresql":
        # Local PostgreSQL configuration
        database_url = os.getenv(
            "DATABASE_URL",
            "postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app"
        )
        
        return {
            "url": database_url,
            "pool_config": {
                "pool_size": int(os.getenv("DB_POOL_SIZE", "5")),
                "max_overflow": int(os.getenv("DB_MAX_OVERFLOW", "10")),
                "pool_timeout": int(os.getenv("DB_POOL_TIMEOUT", "30")),
                "pool_recycle": int(os.getenv("DB_POOL_RECYCLE", "3600")),
                "pool_pre_ping": True,
            },
            "connection_args": {
                "connect_timeout": int(os.getenv("DB_CONNECT_TIMEOUT", "10")),
                "command_timeout": int(os.getenv("DB_COMMAND_TIMEOUT", "30")),
            },
            "type": "postgresql"
        }
    
    else:  # Default to SQLite
        db_path = os.getenv("DB_CONNECTION_STRING", "../instance/kawkawtrack.db")
        
        return {
            "url": f"sqlite:///{db_path}",
            "pool_config": {},
            "connection_args": {},
            "type": "sqlite"
        }

# Get database configuration
db_config = get_database_config()
DATABASE_URL = db_config["url"]
DATABASE_POOL_CONFIG = db_config["pool_config"]
DATABASE_CONNECTION_ARGS = db_config["connection_args"]
DATABASE_TYPE = db_config["type"]

# For backward compatibility
if DATABASE_TYPE == "cloudsql":
    DATABASE_CONNECTION_METHOD = db_config.get("connection_method", "auto")
else:
    DATABASE_CONNECTION_METHOD = None

# Google API Configuration
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")

# Nutrition API Keys
EDAMAM_APP_ID = os.getenv("EDAMAM_APP_ID", "")
EDAMAM_APP_KEY = os.getenv("EDAMAM_APP_KEY", "")
NUTRIWEB_API_KEY = os.getenv("NUTRIWEB_API_KEY", "")
API_NINJAS_API_KEY = os.getenv("API_NINJAS_API_KEY", "")
USDA_API_KEY = os.getenv("USDA_API_KEY", "")
SPOONACULAR_API_KEY = os.getenv("SPOONACULAR_API_KEY", "")

# API Configuration
API_NINJAS_REQUEST_TIMEOUT = int(os.getenv("API_NINJAS_REQUEST_TIMEOUT", "30"))
EDAMAM_REQUEST_TIMEOUT = int(os.getenv("EDAMAM_REQUEST_TIMEOUT", "30"))
GEMINI_REQUEST_TIMEOUT = int(os.getenv("GEMINI_REQUEST_TIMEOUT", "60"))

API_NINJAS_MAX_RETRIES = int(os.getenv("API_NINJAS_MAX_RETRIES", "3"))
EDAMAM_MAX_RETRIES = int(os.getenv("EDAMAM_MAX_RETRIES", "3"))
GEMINI_MAX_RETRIES = int(os.getenv("GEMINI_MAX_RETRIES", "3"))

# Application Settings
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")

# File Upload Settings
UPLOAD_DIR = os.getenv("UPLOAD_DIR", "uploads")
MAX_FILE_SIZE = int(os.getenv("MAX_FILE_SIZE", "10485760"))  # 10MB default

# Redis Configuration
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
REDIS_DB = int(os.getenv("REDIS_DB", "0"))
REDIS_PASSWORD = os.getenv("REDIS_PASSWORD", "")
REDIS_CACHE_TTL = int(os.getenv("REDIS_CACHE_TTL", "3600"))  # 1 hour default for meal analysis
REDIS_NUTRITION_TTL = int(os.getenv("REDIS_NUTRITION_TTL", "86400"))  # 24 hours default for nutrition data