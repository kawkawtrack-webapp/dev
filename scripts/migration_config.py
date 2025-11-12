"""
Migration Configuration for KawKawTrack Application

This module contains configuration settings for migrating from local PostgreSQL
to Google Cloud SQL. It supports both direct IP and Cloud SQL Proxy connections.
"""

import os
import sys
from datetime import datetime
from typing import Dict, List, Any, Optional

# Add parent directory to path to import backend modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import existing configurations
try:
    from backend import config as local_config
    from backend import config_cloudsql
    from backend.utils import cloudsql_connector
except ImportError as e:
    print(f"Warning: Could not import backend modules: {e}")
    local_config = None
    config_cloudsql = None
    cloudsql_connector = None

# Migration Settings
MIGRATION_VERSION = "1.0.0"
MIGRATION_DATE = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Database Tables to Migrate (PostgreSQL)
POSTGRESQL_TABLES = [
    "users",
    "meals", 
    "meal_images",
    "user_health_metrics",
    "nutrition_goals",
    "daily_nutrition_summaries",
    "mood_tracking",
    "water_intake",
    "exercise_logs",
    "user_preferences",
    "food_items",
    "nutrition_data",
    "sleep_tracking",
    "badges",
    "user_badges"
]

# SQLite Tables (Emotion Monitoring)
SQLITE_TABLES = [
    "EmotionRecord",
    "LoginRecord"
]

# Migration Configuration
class MigrationConfig:
    """Configuration class for database migration."""
    
    def __init__(self):
        # Source Database (Local PostgreSQL)
        self.source_db_config = self._get_source_db_config()
        
        # Target Database (Cloud SQL)
        self.target_db_config = self._get_target_db_config()
        
        # Migration Settings
        self.batch_size = int(os.getenv("MIGRATION_BATCH_SIZE", "1000"))
        self.max_retries = int(os.getenv("MIGRATION_MAX_RETRIES", "3"))
        self.retry_delay = float(os.getenv("MIGRATION_RETRY_DELAY", "2.0"))
        self.timeout = int(os.getenv("MIGRATION_TIMEOUT", "300"))
        
        # File Paths
        self.export_dir = os.getenv("MIGRATION_EXPORT_DIR", "migration_exports")
        self.log_dir = os.getenv("MIGRATION_LOG_DIR", "migration_logs")
        self.backup_dir = os.getenv("MIGRATION_BACKUP_DIR", "migration_backups")
        
        # Migration Options
        self.dry_run = os.getenv("MIGRATION_DRY_RUN", "false").lower() == "true"
        self.verify_data = os.getenv("MIGRATION_VERIFY_DATA", "true").lower() == "true"
        self.create_backups = os.getenv("MIGRATION_CREATE_BACKUPS", "true").lower() == "true"
        self.preserve_ids = os.getenv("MIGRATION_PRESERVE_IDS", "true").lower() == "true"
        
        # Connection Methods
        self.cloudsql_connection_method = os.getenv("CLOUD_SQL_CONNECTION_METHOD", "auto")
        
        # Create necessary directories
        self._create_directories()
    
    def _get_source_db_config(self) -> Dict[str, Any]:
        """Get source database configuration (local PostgreSQL)."""
        if local_config:
            return {
                "url": local_config.DATABASE_URL,
                "type": local_config.DATABASE_TYPE,
                "pool_config": local_config.DATABASE_POOL_CONFIG,
                "connection_args": local_config.DATABASE_CONNECTION_ARGS
            }
        else:
            # Fallback configuration
            return {
                "url": os.getenv("SOURCE_DATABASE_URL", "postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app"),
                "type": "postgresql",
                "pool_config": {
                    "pool_size": 5,
                    "max_overflow": 10,
                    "pool_timeout": 30,
                    "pool_recycle": 3600,
                    "pool_pre_ping": True,
                },
                "connection_args": {
                    "connect_timeout": 10,
                    "command_timeout": 30,
                }
            }
    
    def _get_target_db_config(self) -> Dict[str, Any]:
        """Get target database configuration (Cloud SQL)."""
        if config_cloudsql:
            return {
                "url": config_cloudsql.get_cloud_sql_connection_url(),
                "type": "cloudsql",
                "connection_method": config_cloudsql.get_connection_method(),
                "pool_config": config_cloudsql.get_connection_pool_config(),
                "connection_args": config_cloudsql.get_connection_args(),
                "connection_name": config_cloudsql.CLOUD_SQL_CONNECTION_NAME,
                "instance_id": config_cloudsql.CLOUD_SQL_INSTANCE_ID,
                "database_name": config_cloudsql.CLOUD_SQL_DB_NAME,
                "user": config_cloudsql.CLOUD_SQL_DB_USER,
                "ssl_mode": config_cloudsql.CLOUD_SQL_SSL_MODE,
            }
        else:
            # Fallback configuration
            connection_name = os.getenv("CLOUD_SQL_CONNECTION_NAME", "gaia-capstone6-prd:us-central1:kktweb-app")
            public_ip = os.getenv("CLOUD_SQL_PUBLIC_IP", "34.72.34.171")
            db_name = os.getenv("CLOUD_SQL_DB_NAME", "kktweb_app")
            db_user = os.getenv("CLOUD_SQL_DB_USER", "kkt_user")
            db_password = os.getenv("CLOUD_SQL_DB_PASSWORD", "a%4h()q^|}Jhg&8O")
            
            return {
                "url": f"postgresql://{db_user}:{db_password}@{public_ip}:5432/{db_name}",
                "type": "cloudsql",
                "connection_method": self.cloudsql_connection_method,
                "pool_config": {
                    "pool_size": 10,
                    "max_overflow": 20,
                    "pool_timeout": 30,
                    "pool_recycle": 3600,
                    "pool_pre_ping": True,
                },
                "connection_args": {
                    "connect_timeout": 10,
                    "command_timeout": 30,
                    "sslmode": "require",
                },
                "connection_name": connection_name,
                "instance_id": "kktweb-app",
                "database_name": db_name,
                "user": db_user,
                "ssl_mode": "require",
            }
    
    def _create_directories(self):
        """Create necessary directories for migration."""
        directories = [self.export_dir, self.log_dir, self.backup_dir]
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
    
    def get_table_migration_order(self) -> List[str]:
        """Get tables in migration order (respecting foreign key constraints)."""
        return [
            # Tables without dependencies first
            "users",
            "badges",
            "food_items",
            "nutrition_data",
            
            # Tables with dependencies
            "user_preferences",
            "user_health_metrics",
            "nutrition_goals",
            "meals",
            "meal_images",
            "daily_nutrition_summaries",
            "mood_tracking",
            "water_intake",
            "exercise_logs",
            "sleep_tracking",
            "user_badges",
        ]
    
    def get_sqlite_table_migration_order(self) -> List[str]:
        """Get SQLite tables in migration order."""
        return [
            "EmotionRecord",
            "LoginRecord"
        ]
    
    def get_export_file_path(self, table_name: str) -> str:
        """Get export file path for a table."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return os.path.join(self.export_dir, f"{table_name}_{timestamp}.csv")
    
    def get_log_file_path(self, migration_type: str) -> str:
        """Get log file path for migration."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return os.path.join(self.log_dir, f"{migration_type}_{timestamp}.log")
    
    def get_backup_file_path(self, table_name: str) -> str:
        """Get backup file path for a table."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return os.path.join(self.backup_dir, f"{table_name}_{timestamp}.sql")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary."""
        return {
            "migration_version": MIGRATION_VERSION,
            "migration_date": MIGRATION_DATE,
            "source_db": self.source_db_config,
            "target_db": self.target_db_config,
            "batch_size": self.batch_size,
            "max_retries": self.max_retries,
            "retry_delay": self.retry_delay,
            "timeout": self.timeout,
            "export_dir": self.export_dir,
            "log_dir": self.log_dir,
            "backup_dir": self.backup_dir,
            "dry_run": self.dry_run,
            "verify_data": self.verify_data,
            "create_backups": self.create_backups,
            "preserve_ids": self.preserve_ids,
            "postgresql_tables": POSTGRESQL_TABLES,
            "sqlite_tables": SQLITE_TABLES,
        }

# Global configuration instance
migration_config = MigrationConfig()

# Data Type Mappings (PostgreSQL to Cloud SQL PostgreSQL)
DATA_TYPE_MAPPINGS = {
    # Numeric types
    "integer": "INTEGER",
    "bigint": "BIGINT",
    "smallint": "SMALLINT",
    "decimal": "DECIMAL",
    "numeric": "NUMERIC",
    "real": "REAL",
    "double precision": "DOUBLE PRECISION",
    "serial": "SERIAL",
    "bigserial": "BIGSERIAL",
    
    # Character types
    "character varying": "VARCHAR",
    "varchar": "VARCHAR",
    "character": "CHAR",
    "char": "CHAR",
    "text": "TEXT",
    
    # Date/Time types
    "timestamp": "TIMESTAMP",
    "timestamp without time zone": "TIMESTAMP",
    "timestamp with time zone": "TIMESTAMPTZ",
    "date": "DATE",
    "time": "TIME",
    "time without time zone": "TIME",
    "time with time zone": "TIMETZ",
    
    # Boolean type
    "boolean": "BOOLEAN",
    "bool": "BOOLEAN",
    
    # Binary data types
    "bytea": "BYTEA",
    
    # JSON types
    "json": "JSON",
    "jsonb": "JSONB",
    
    # UUID type
    "uuid": "UUID",
}

# Column Transformations
COLUMN_TRANSFORMATIONS = {
    # Table-specific column transformations
    "users": {
        "created_at": "created_at",
        "updated_at": "updated_at",
        "email": "email",
        "password_hash": "password_hash",
    },
    "meals": {
        "created_at": "created_at",
        "updated_at": "updated_at",
        "user_id": "user_id",
    },
    # Add more table-specific transformations as needed
}

# Migration Status Constants
class MigrationStatus:
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    ROLLED_BACK = "rolled_back"

# Error Messages
ERROR_MESSAGES = {
    "connection_failed": "Failed to connect to database",
    "table_not_found": "Table not found in source database",
    "data_validation_failed": "Data validation failed",
    "foreign_key_violation": "Foreign key constraint violation",
    "duplicate_key": "Duplicate key violation",
    "data_type_mismatch": "Data type mismatch",
    "timeout_exceeded": "Migration timeout exceeded",
    "insufficient_permissions": "Insufficient database permissions",
    "disk_space_full": "Insufficient disk space",
    "network_error": "Network connection error",
}

# Success Messages
SUCCESS_MESSAGES = {
    "migration_completed": "Migration completed successfully",
    "data_validated": "Data validation passed",
    "backup_created": "Backup created successfully",
    "connection_established": "Database connection established",
    "table_migrated": "Table migrated successfully",
}