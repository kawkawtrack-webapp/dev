"""
Rollback Migration Script for KawKawTrack

This script rolls back changes made during migration to Cloud SQL.
It can drop migrated tables, restore from backups, and reset migration state.
"""

import os
import sys
import json
import logging
import time
from datetime import datetime
from typing import Dict, List, Any, Optional, Tuple
import sqlalchemy
from sqlalchemy import create_engine, text, inspect
from sqlalchemy.exc import SQLAlchemyError, OperationalError

# Add parent directory to path to import migration config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.migration_config import (
    migration_config, 
    POSTGRESQL_TABLES, 
    SQLITE_TABLES,
    MigrationStatus,
    ERROR_MESSAGES,
    SUCCESS_MESSAGES
)

class MigrationRollback:
    """Rollback manager for database migration."""
    
    def __init__(self, config=None):
        """
        Initialize the migration rollback manager.
        
        Args:
            config: Migration configuration (optional)
        """
        self.config = config or migration_config
        self.cloudsql_engine = None
        self.logger = self._setup_logger()
        self.rollback_stats = {
            "tables_rolled_back": 0,
            "tables_failed": 0,
            "backups_restored": 0,
            "backups_failed": 0,
            "start_time": None,
            "end_time": None,
            "errors": [],
            "rollback_results": {}
        }
    
    def _setup_logger(self) -> logging.Logger:
        """Set up logging for the rollback process."""
        logger = logging.getLogger("migration_rollback")
        logger.setLevel(logging.INFO)
        
        # Create log file
        log_file = self.config.get_log_file_path("rollback")
        
        # Create file handler
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.INFO)
        
        # Create console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # Create formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        # Add handlers to logger
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
        return logger
    
    def connect_cloudsql(self) -> bool:
        """
        Connect to Cloud SQL database.
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            db_config = self.config.target_db_config
            
            # Use Cloud SQL connector if available
            try:
                from backend.utils.cloudsql_connector import CloudSQLConnector
                connector = CloudSQLConnector()
                self.cloudsql_engine = connector.get_engine()
                self.logger.info("Connected to Cloud SQL using CloudSQLConnector")
            except ImportError:
                # Fallback to direct connection
                self.cloudsql_engine = create_engine(
                    db_config["url"],
                    **db_config["pool_config"],
                    connect_args=db_config["connection_args"]
                )
                self.logger.info("Connected to Cloud SQL using direct connection")
            
            # Test connection
            with self.cloudsql_engine.connect() as conn:
                result = conn.execute(text("SELECT 1"))
                result.fetchone()
            
            self.logger.info("Successfully connected to Cloud SQL database")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to connect to Cloud SQL: {str(e)}")
            self.rollback_stats["errors"].append(f"Cloud SQL connection failed: {str(e)}")
            return False
    
    def table_exists(self, table_name: str) -> bool:
        """
        Check if a table exists in the database.
        
        Args:
            table_name: Name of the table
            
        Returns:
            True if table exists, False otherwise
        """
        try:
            inspector = inspect(self.cloudsql_engine)
            return table_name in inspector.get_table_names()
        except Exception as e:
            self.logger.error(f"Failed to check if table {table_name} exists: {str(e)}")
            return False
    
    def drop_table(self, table_name: str) -> Tuple[bool, str]:
        """
        Drop a table from the database.
        
        Args:
            table_name: Name of the table to drop
            
        Returns:
            Tuple of (success, message)
        """
        try:
            if not self.table_exists(table_name):
                return True, f"Table {table_name} does not exist"
            
            with self.cloudsql_engine.connect() as conn:
                # Drop foreign key constraints first
                self._drop_foreign_key_constraints(conn, table_name)
                
                # Drop the table
                conn.execute(text(f"DROP TABLE IF EXISTS {table_name} CASCADE"))
                conn.commit()
            
            self.logger.info(f"Successfully dropped table: {table_name}")
            return True, f"Table {table_name} dropped successfully"
            
        except Exception as e:
            self.logger.error(f"Failed to drop table {table_name}: {str(e)}")
            return False, f"Failed to drop table {table_name}: {str(e)}"
    
    def _drop_foreign_key_constraints(self, conn, table_name: str):
        """
        Drop foreign key constraints for a table.
        
        Args:
            conn: Database connection
            table_name: Name of the table
        """
        try:
            # Get foreign key constraints
            inspector = inspect(self.cloudsql_engine)
            foreign_keys = inspector.get_foreign_keys(table_name)
            
            for fk in foreign_keys:
                constraint_name = fk.get("name")
                if constraint_name:
                    conn.execute(text(f"ALTER TABLE {table_name} DROP CONSTRAINT IF EXISTS {constraint_name}"))
                    self.logger.info(f"Dropped foreign key constraint: {constraint_name}")
            
        except Exception as e:
            self.logger.warning(f"Failed to drop foreign key constraints for {table_name}: {str(e)}")
    
    def truncate_table(self, table_name: str) -> Tuple[bool, str]:
        """
        Truncate a table (remove all data but keep structure).
        
        Args:
            table_name: Name of the table to truncate
            
        Returns:
            Tuple of (success, message)
        """
        try:
            if not self.table_exists(table_name):
                return True, f"Table {table_name} does not exist"
            
            with self.cloudsql_engine.connect() as conn:
                # Disable foreign key checks temporarily
                conn.execute(text("SET session_replication_role = replica;"))
                
                # Truncate the table
                conn.execute(text(f"TRUNCATE TABLE {table_name} CASCADE"))
                
                # Re-enable foreign key checks
                conn.execute(text("SET session_replication_role = DEFAULT;"))
                
                conn.commit()
            
            self.logger.info(f"Successfully truncated table: {table_name}")
            return True, f"Table {table_name} truncated successfully"
            
        except Exception as e:
            self.logger.error(f"Failed to truncate table {table_name}: {str(e)}")
            return False, f"Failed to truncate table {table_name}: {str(e)}"
    
    def restore_from_backup(self, backup_file: str) -> Tuple[bool, str]:
        """
        Restore database from backup file.
        
        Args:
            backup_file: Path to backup SQL file
            
        Returns:
            Tuple of (success, message)
        """
        try:
            if not os.path.exists(backup_file):
                return False, f"Backup file not found: {backup_file}"
            
            # Read and execute backup SQL
            with open(backup_file, 'r', encoding='utf-8') as f:
                backup_sql = f.read()
            
            with self.cloudsql_engine.connect() as conn:
                # Execute backup SQL
                conn.execute(text(backup_sql))
                conn.commit()
            
            self.logger.info(f"Successfully restored from backup: {backup_file}")
            return True, f"Database restored from {backup_file}"
            
        except Exception as e:
            self.logger.error(f"Failed to restore from backup {backup_file}: {str(e)}")
            return False, f"Failed to restore from backup: {str(e)}"
    
    def find_backup_files(self) -> List[str]:
        """
        Find backup files in the backup directory.
        
        Returns:
            List of backup file paths
        """
        try:
            backup_dir = self.config.backup_dir
            if not os.path.exists(backup_dir):
                self.logger.warning(f"Backup directory not found: {backup_dir}")
                return []
            
            # Find SQL backup files
            import glob
            backup_files = glob.glob(os.path.join(backup_dir, "*.sql"))
            
            # Sort by modification time (newest first)
            backup_files.sort(key=os.path.getmtime, reverse=True)
            
            return backup_files
            
        except Exception as e:
            self.logger.error(f"Failed to find backup files: {str(e)}")
            return []
    
    def rollback_table(self, table_name: str, rollback_type: str = "drop") -> Tuple[bool, Dict[str, Any]]:
        """
        Rollback a single table.
        
        Args:
            table_name: Name of the table to rollback
            rollback_type: Type of rollback ("drop", "truncate", "restore")
            
        Returns:
            Tuple of (success, result_details)
        """
        result = {
            "table_name": table_name,
            "rollback_type": rollback_type,
            "status": "failed",
            "message": "",
            "timestamp": datetime.now().isoformat()
        }
        
        try:
            if rollback_type == "drop":
                success, message = self.drop_table(table_name)
            elif rollback_type == "truncate":
                success, message = self.truncate_table(table_name)
            elif rollback_type == "restore":
                # Find the most recent backup for this table
                backup_files = self.find_backup_files()
                table_backup = None
                
                for backup_file in backup_files:
                    if table_name in os.path.basename(backup_file):
                        table_backup = backup_file
                        break
                
                if not table_backup:
                    result["message"] = f"No backup file found for table {table_name}"
                    return False, result
                
                success, message = self.restore_from_backup(table_backup)
            else:
                result["message"] = f"Unknown rollback type: {rollback_type}"
                return False, result
            
            result["status"] = "passed" if success else "failed"
            result["message"] = message
            
            return success, result
            
        except Exception as e:
            self.logger.error(f"Failed to rollback table {table_name}: {str(e)}")
            result["message"] = f"Rollback failed: {str(e)}"
            return False, result
    
    def rollback_all_tables(self, rollback_type: str = "drop") -> bool:
        """
        Rollback all migrated tables.
        
        Args:
            rollback_type: Type of rollback ("drop", "truncate", "restore")
            
        Returns:
            True if rollback successful, False otherwise
        """
        if not self.cloudsql_engine:
            if not self.connect_cloudsql():
                return False
        
        try:
            tables_to_rollback = self.config.get_table_migration_order()
            
            # Reverse order for rollback (dependencies first)
            tables_to_rollback.reverse()
            
            for table_name in tables_to_rollback:
                self.logger.info(f"Rolling back table: {table_name} (type: {rollback_type})")
                
                # Check if table exists
                if not self.table_exists(table_name):
                    self.logger.info(f"Table {table_name} does not exist, skipping")
                    continue
                
                # Rollback table
                success, result = self.rollback_table(table_name, rollback_type)
                
                if success:
                    self.rollback_stats["tables_rolled_back"] += 1
                else:
                    self.rollback_stats["tables_failed"] += 1
                    self.rollback_stats["errors"].append(result["message"])
                
                self.rollback_stats["rollback_results"][table_name] = result
            
            # Determine overall success
            all_passed = self.rollback_stats["tables_failed"] == 0
            
            self.logger.info(f"Rollback completed. Tables rolled back: {self.rollback_stats['tables_rolled_back']}")
            self.logger.info(f"Tables failed: {self.rollback_stats['tables_failed']}")
            
            return all_passed
            
        except Exception as e:
            self.logger.error(f"Table rollback failed: {str(e)}")
            self.rollback_stats["errors"].append(f"Table rollback failed: {str(e)}")
            return False
    
    def reset_migration_state(self) -> bool:
        """
        Reset migration state by cleaning up migration artifacts.
        
        Returns:
            True if reset successful, False otherwise
        """
        try:
            # Clean up export files
            export_dir = self.config.export_dir
            if os.path.exists(export_dir):
                import shutil
                shutil.rmtree(export_dir)
                os.makedirs(export_dir, exist_ok=True)
                self.logger.info("Cleaned up export directory")
            
            # Clean up log files
            log_dir = self.config.log_dir
            if os.path.exists(log_dir):
                import shutil
                shutil.rmtree(log_dir)
                os.makedirs(log_dir, exist_ok=True)
                self.logger.info("Cleaned up log directory")
            
            # Reset migration configuration
            self.config.dry_run = False
            self.config.verify_data = True
            self.config.create_backups = True
            
            self.logger.info("Migration state reset completed")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to reset migration state: {str(e)}")
            self.rollback_stats["errors"].append(f"State reset failed: {str(e)}")
            return False
    
    def create_rollback_report(self) -> str:
        """
        Create rollback report file.
        
        Returns:
            Path to report file
        """
        try:
            report = {
                "rollback_version": "1.0.0",
                "rollback_date": datetime.now().isoformat(),
                "target_database": self.config.target_db_config,
                "rollback_statistics": self.rollback_stats,
                "configuration": self.config.to_dict()
            }
            
            report_file = os.path.join(self.config.log_dir, "rollback_report.json")
            with open(report_file, 'w', encoding='utf-8') as jsonfile:
                json.dump(report, jsonfile, indent=2, default=str)
            
            self.logger.info(f"Rollback report created: {report_file}")
            return report_file
            
        except Exception as e:
            self.logger.error(f"Failed to create rollback report: {str(e)}")
            return ""
    
    def rollback_migration(self, rollback_type: str = "drop", reset_state: bool = False) -> bool:
        """
        Perform complete migration rollback.
        
        Args:
            rollback_type: Type of rollback ("drop", "truncate", "restore")
            reset_state: Whether to reset migration state
            
        Returns:
            True if rollback successful, False otherwise
        """
        self.logger.info(f"Starting migration rollback (type: {rollback_type})")
        self.rollback_stats["start_time"] = datetime.now().isoformat()
        
        try:
            # Rollback all tables
            rollback_passed = self.rollback_all_tables(rollback_type)
            
            # Reset migration state if requested
            if reset_state:
                state_reset = self.reset_migration_state()
                if not state_reset:
                    self.logger.warning("Failed to reset migration state")
            
            # Create rollback report
            report_file = self.create_rollback_report()
            
            self.rollback_stats["end_time"] = datetime.now().isoformat()
            
            # Log final results
            self.logger.info("Migration rollback completed")
            self.logger.info(f"Overall status: {'PASSED' if rollback_passed else 'FAILED'}")
            self.logger.info(f"Tables rolled back: {self.rollback_stats['tables_rolled_back']}")
            self.logger.info(f"Tables failed: {self.rollback_stats['tables_failed']}")
            
            if self.rollback_stats["errors"]:
                self.logger.warning("Rollback completed with errors:")
                for error in self.rollback_stats["errors"]:
                    self.logger.warning(f"  - {error}")
            
            return rollback_passed
            
        except Exception as e:
            self.logger.error(f"Migration rollback failed: {str(e)}")
            self.rollback_stats["errors"].append(f"Rollback failed: {str(e)}")
            self.rollback_stats["end_time"] = datetime.now().isoformat()
            return False
    
    def close_connections(self):
        """Close database connections."""
        if self.cloudsql_engine:
            self.cloudsql_engine.dispose()
            self.logger.info("Cloud SQL connection closed")

def main():
    """Main function to run the rollback process."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Rollback KawKawTrack database migration")
    parser.add_argument(
        "--type", 
        choices=["drop", "truncate", "restore"], 
        default="drop",
        help="Type of rollback to perform"
    )
    parser.add_argument(
        "--reset-state", 
        action="store_true",
        help="Reset migration state after rollback"
    )
    parser.add_argument(
        "--dry-run", 
        action="store_true",
        help="Perform a dry run without making changes"
    )
    
    args = parser.parse_args()
    
    print(f"Starting migration rollback for KawKawTrack (type: {args.type})...")
    
    # Create rollback manager
    rollback_manager = MigrationRollback()
    
    if args.dry_run:
        rollback_manager.config.dry_run = True
        print("🔍 Running in dry-run mode - no changes will be made")
    
    try:
        # Perform rollback
        success = rollback_manager.rollback_migration(args.type, args.reset_state)
        
        if success:
            print("✅ Migration rollback completed successfully!")
            print(f"📊 Rollback statistics:")
            print(f"   - Tables rolled back: {rollback_manager.rollback_stats['tables_rolled_back']}")
            print(f"   - Tables failed: {rollback_manager.rollback_stats['tables_failed']}")
            if args.reset_state:
                print("   - Migration state reset: Yes")
        else:
            print("❌ Migration rollback failed!")
            print(f"📄 Check log file for details: {rollback_manager.config.get_log_file_path('rollback')}")
            return 1
    
    except Exception as e:
        print(f"❌ Rollback process failed with error: {str(e)}")
        return 1
    
    finally:
        rollback_manager.close_connections()
    
    return 0

if __name__ == "__main__":
    sys.exit(main())