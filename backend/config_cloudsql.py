"""
Cloud SQL Configuration for KawKawTrack Application

This module contains configuration settings for Google Cloud SQL PostgreSQL connection.
It supports both direct IP connection and Cloud SQL Proxy connection methods.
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

# Cloud SQL Connection Settings
CLOUD_SQL_CONNECTION_NAME = os.getenv(
    "CLOUD_SQL_CONNECTION_NAME", 
    "gaia-capstone6-prd:us-central1:kktweb-app"
)

CLOUD_SQL_PUBLIC_IP = os.getenv(
    "CLOUD_SQL_PUBLIC_IP", 
    "34.72.34.171"
)

CLOUD_SQL_OUTGOING_IP = os.getenv(
    "CLOUD_SQL_OUTGOING_IP", 
    "34.122.186.17"
)

CLOUD_SQL_INSTANCE_ID = os.getenv(
    "CLOUD_SQL_INSTANCE_ID", 
    "kktweb-app"
)

# Database Credentials
CLOUD_SQL_DB_NAME = os.getenv(
    "CLOUD_SQL_DB_NAME", 
    "kktweb_app"
)

CLOUD_SQL_DB_USER = os.getenv(
    "CLOUD_SQL_DB_USER", 
    "kkt_user"
)

CLOUD_SQL_DB_PASSWORD = os.getenv(
    "CLOUD_SQL_DB_PASSWORD", 
    "a%4h()q^|}Jhg&8O"
)

# Connection Method Configuration
# Options: "direct_ip", "cloud_sql_proxy", "auto"
CLOUD_SQL_CONNECTION_METHOD = os.getenv(
    "CLOUD_SQL_CONNECTION_METHOD", 
    "auto"
)

# Connection Pool Settings
CLOUD_SQL_POOL_SIZE = int(os.getenv("CLOUD_SQL_POOL_SIZE", "10"))
CLOUD_SQL_MAX_OVERFLOW = int(os.getenv("CLOUD_SQL_MAX_OVERFLOW", "20"))
CLOUD_SQL_POOL_TIMEOUT = int(os.getenv("CLOUD_SQL_POOL_TIMEOUT", "30"))
CLOUD_SQL_POOL_RECYCLE = int(os.getenv("CLOUD_SQL_POOL_RECYCLE", "3600"))

# SSL Configuration
CLOUD_SQL_SSL_MODE = os.getenv("CLOUD_SQL_SSL_MODE", "require")
CLOUD_SQL_SSL_CERT_PATH = os.getenv("CLOUD_SQL_SSL_CERT_PATH", "")

# Connection Timeout Settings
CLOUD_SQL_CONNECT_TIMEOUT = int(os.getenv("CLOUD_SQL_CONNECT_TIMEOUT", "10"))
CLOUD_SQL_COMMAND_TIMEOUT = int(os.getenv("CLOUD_SQL_COMMAND_TIMEOUT", "30"))

# Retry Configuration
CLOUD_SQL_MAX_RETRIES = int(os.getenv("CLOUD_SQL_MAX_RETRIES", "3"))
CLOUD_SQL_RETRY_DELAY = float(os.getenv("CLOUD_SQL_RETRY_DELAY", "1.0"))

# Cloud SQL Proxy Settings (when using proxy)
CLOUD_SQL_PROXY_PORT = int(os.getenv("CLOUD_SQL_PROXY_PORT", "5433"))
CLOUD_SQL_PROXY_SOCKET_PATH = os.getenv(
    "CLOUD_SQL_PROXY_SOCKET_PATH", 
    "/cloudsql/{}".format(CLOUD_SQL_CONNECTION_NAME)
)

# Environment Detection
def is_cloud_environment():
    """Check if running in Google Cloud environment"""
    return os.getenv("GAE_ENV") is not None or os.getenv("K_SERVICE") is not None

def get_connection_method():
    """Determine the best connection method based on environment"""
    method = CLOUD_SQL_CONNECTION_METHOD.lower()
    
    if method == "auto":
        if is_cloud_environment():
            return "cloud_sql_proxy"
        else:
            return "direct_ip"
    
    return method

# Connection URL Builders
def build_direct_ip_connection_url():
    """Build connection URL for direct IP connection"""
    return (
        f"postgresql://{CLOUD_SQL_DB_USER}:{CLOUD_SQL_DB_PASSWORD}"
        f"@{CLOUD_SQL_PUBLIC_IP}:5432/{CLOUD_SQL_DB_NAME}"
    )

def build_proxy_connection_url():
    """Build connection URL for Cloud SQL Proxy connection"""
    return (
        f"postgresql://{CLOUD_SQL_DB_USER}:{CLOUD_SQL_DB_PASSWORD}"
        f"@localhost:{CLOUD_SQL_PROXY_PORT}/{CLOUD_SQL_DB_NAME}"
    )

def build_unix_socket_connection_url():
    """Build connection URL for Unix socket connection (Cloud Run)"""
    return (
        f"postgresql+pg8000://{CLOUD_SQL_DB_USER}:{CLOUD_SQL_DB_PASSWORD}"
        f"@/{CLOUD_SQL_DB_NAME}?host={CLOUD_SQL_PROXY_SOCKET_PATH}"
    )

def get_cloud_sql_connection_url():
    """Get the appropriate connection URL based on connection method"""
    method = get_connection_method()
    
    if method == "direct_ip":
        return build_direct_ip_connection_url()
    elif method == "cloud_sql_proxy":
        if is_cloud_environment():
            return build_unix_socket_connection_url()
        else:
            return build_proxy_connection_url()
    else:
        raise ValueError(f"Unsupported connection method: {method}")

# Connection Pool Configuration
def get_connection_pool_config():
    """Get connection pool configuration"""
    return {
        "pool_size": CLOUD_SQL_POOL_SIZE,
        "max_overflow": CLOUD_SQL_MAX_OVERFLOW,
        "pool_timeout": CLOUD_SQL_POOL_TIMEOUT,
        "pool_recycle": CLOUD_SQL_POOL_RECYCLE,
        "pool_pre_ping": True,
    }

# SSL Configuration
def get_ssl_config():
    """Get SSL configuration for connection"""
    ssl_config = {"sslmode": CLOUD_SQL_SSL_MODE}
    
    if CLOUD_SQL_SSL_CERT_PATH:
        ssl_config["sslcert"] = CLOUD_SQL_SSL_CERT_PATH
    
    return ssl_config

# Connection Arguments
def get_connection_args():
    """Get connection arguments for SQLAlchemy"""
    args = {
        "connect_timeout": CLOUD_SQL_CONNECT_TIMEOUT,
        **get_ssl_config()
    }
    
    # command_timeout is not a valid psycopg2 connection argument
    # It should be set at the query level if needed
    
    return args

# Export main configuration
CLOUD_SQL_DATABASE_URL = get_cloud_sql_connection_url()
CLOUD_SQL_CONNECTION_POOL_CONFIG = get_connection_pool_config()
CLOUD_SQL_CONNECTION_ARGS = get_connection_args()