"""
Cloud SQL Connector for KawKawTrack Application

This module provides helper functions to establish and manage Cloud SQL connections.
It supports both direct IP connection and Cloud SQL Proxy connection methods.
"""

import os
import time
import logging
from typing import Optional, Dict, Any
import sqlalchemy
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError, OperationalError
from sqlalchemy.pool import QueuePool

# Configure logging
logger = logging.getLogger(__name__)

class CloudSQLConnector:
    """
    Cloud SQL connection manager with retry logic and connection pooling.
    """
    
    def __init__(self, config_module=None):
        """
        Initialize the Cloud SQL connector.
        
        Args:
            config_module: Configuration module with Cloud SQL settings
        """
        if config_module is None:
            from backend import config_cloudsql
            self.config = config_cloudsql
        else:
            self.config = config_module
            
        self.engine = None
        self.connection_method = self.config.get_connection_method()
        
    def create_engine(self) -> sqlalchemy.engine.Engine:
        """
        Create SQLAlchemy engine with Cloud SQL configuration.
        
        Returns:
            SQLAlchemy engine instance
        """
        try:
            database_url = self.config.get_cloud_sql_connection_url()
            pool_config = self.config.get_connection_pool_config()
            connection_args = self.config.get_connection_args()
            
            # Create engine with connection pooling
            engine = create_engine(
                database_url,
                **pool_config,
                connect_args=connection_args,
                echo=False  # Set to True for SQL logging in development
            )
            
            logger.info(f"Created Cloud SQL engine using {self.connection_method} method")
            return engine
            
        except Exception as e:
            logger.error(f"Failed to create Cloud SQL engine: {str(e)}")
            raise
    
    def test_connection(self, engine: Optional[sqlalchemy.engine.Engine] = None) -> bool:
        """
        Test Cloud SQL connection.
        
        Args:
            engine: SQLAlchemy engine instance (optional)
            
        Returns:
            True if connection is successful, False otherwise
        """
        if engine is None:
            if self.engine is None:
                self.engine = self.create_engine()
            engine = self.engine
            
        try:
            with engine.connect() as connection:
                result = connection.execute(text("SELECT 1"))
                logger.info("Cloud SQL connection test successful")
                return True
                
        except OperationalError as e:
            logger.error(f"Cloud SQL connection test failed (OperationalError): {str(e)}")
            return False
            
        except SQLAlchemyError as e:
            logger.error(f"Cloud SQL connection test failed (SQLAlchemyError): {str(e)}")
            return False
            
        except Exception as e:
            logger.error(f"Cloud SQL connection test failed (Unexpected): {str(e)}")
            return False
    
    def get_engine(self) -> sqlalchemy.engine.Engine:
        """
        Get or create SQLAlchemy engine with retry logic.
        
        Returns:
            SQLAlchemy engine instance
        """
        if self.engine is None:
            self.engine = self._create_engine_with_retry()
            
        return self.engine
    
    def _create_engine_with_retry(self) -> sqlalchemy.engine.Engine:
        """
        Create engine with retry logic.
        
        Returns:
            SQLAlchemy engine instance
        """
        max_retries = self.config.CLOUD_SQL_MAX_RETRIES
        retry_delay = self.config.CLOUD_SQL_RETRY_DELAY
        
        for attempt in range(max_retries + 1):
            try:
                engine = self.create_engine()
                
                # Test the connection
                if self.test_connection(engine):
                    return engine
                else:
                    raise OperationalError("Connection test failed", {}, None)
                    
            except Exception as e:
                if attempt == max_retries:
                    logger.error(f"Failed to create Cloud SQL engine after {max_retries + 1} attempts: {str(e)}")
                    raise
                    
                logger.warning(f"Cloud SQL engine creation attempt {attempt + 1} failed: {str(e)}. Retrying in {retry_delay} seconds...")
                time.sleep(retry_delay)
                
                # Exponential backoff
                retry_delay *= 2
    
    def close_connection(self):
        """Close the database connection."""
        if self.engine is not None:
            self.engine.dispose()
            self.engine = None
            logger.info("Cloud SQL connection closed")
    
    def get_connection_info(self) -> Dict[str, Any]:
        """
        Get connection information for debugging.
        
        Returns:
            Dictionary with connection details
        """
        return {
            "connection_method": self.connection_method,
            "connection_name": self.config.CLOUD_SQL_CONNECTION_NAME,
            "instance_id": self.config.CLOUD_SQL_INSTANCE_ID,
            "database_name": self.config.CLOUD_SQL_DB_NAME,
            "user": self.config.CLOUD_SQL_DB_USER,
            "is_cloud_environment": self.config.is_cloud_environment(),
            "pool_size": self.config.CLOUD_SQL_POOL_SIZE,
            "max_overflow": self.config.CLOUD_SQL_MAX_OVERFLOW,
            "ssl_mode": self.config.CLOUD_SQL_SSL_MODE,
        }

def create_cloudsql_connection() -> sqlalchemy.engine.Engine:
    """
    Convenience function to create a Cloud SQL connection.
    
    Returns:
        SQLAlchemy engine instance
    """
    connector = CloudSQLConnector()
    return connector.get_engine()

def test_cloudsql_connection() -> bool:
    """
    Convenience function to test Cloud SQL connection.
    
    Returns:
        True if connection is successful, False otherwise
    """
    connector = CloudSQLConnector()
    return connector.test_connection()

def get_cloudsql_connection_info() -> Dict[str, Any]:
    """
    Convenience function to get Cloud SQL connection information.
    
    Returns:
        Dictionary with connection details
    """
    connector = CloudSQLConnector()
    return connector.get_connection_info()

# Connection context manager
class CloudSQLConnection:
    """
    Context manager for Cloud SQL connections.
    """
    
    def __init__(self):
        self.connector = CloudSQLConnector()
        self.engine = None
        self.connection = None
    
    def __enter__(self):
        self.engine = self.connector.get_engine()
        self.connection = self.engine.connect()
        return self.connection
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.connection is not None:
            self.connection.close()
        self.connector.close_connection()

# Example usage:
# with CloudSQLConnection() as conn:
#     result = conn.execute(text("SELECT * FROM users"))
#     users = result.fetchall()