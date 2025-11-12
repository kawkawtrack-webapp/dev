"""
Main Migration Script for KawKawTrack to Cloud SQL

This script orchestrates the entire migration process from local PostgreSQL to Cloud SQL.
It handles export, import, verification, and rollback operations with proper error handling.
"""

import os
import sys
import json
import logging
import time
import argparse
from datetime import datetime
from typing import Dict, List, Any, Optional

# Add parent directory to path to import migration modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.migration_config import (
    migration_config, 
    POSTGRESQL_TABLES, 
    SQLITE_TABLES,
    MigrationStatus,
    ERROR_MESSAGES,
    SUCCESS_MESSAGES
)
from scripts.export_local_data import LocalDataExporter
from scripts.import_to_cloudsql import CloudSQLImporter
from scripts.verify_migration import MigrationVerifier
from scripts.rollback_migration import MigrationRollback

class CloudSQLMigration:
    """Main migration orchestrator for Cloud SQL migration."""
    
    def __init__(self, config=None):
        """
        Initialize the migration orchestrator.
        
        Args:
            config: Migration configuration (optional)
        """
        self.config = config or migration_config
        self.logger = self._setup_logger()
        self.migration_stats = {
            "migration_version": "1.0.0",
            "start_time": None,
            "end_time": None,
            "status": MigrationStatus.PENDING,
            "steps_completed": [],
            "steps_failed": [],
            "errors": [],
            "export_stats": {},
            "import_stats": {},
            "verification_stats": {}
        }
    
    def _setup_logger(self) -> logging.Logger:
        """Set up logging for the migration process."""
        logger = logging.getLogger("cloudsql_migration")
        logger.setLevel(logging.INFO)
        
        # Create log file
        log_file = self.config.get_log_file_path("migration")
        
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
    
    def validate_prerequisites(self) -> bool:
        """
        Validate migration prerequisites.
        
        Returns:
            True if prerequisites are met, False otherwise
        """
        self.logger.info("Validating migration prerequisites...")
        
        try:
            # Check if required modules are available
            required_modules = [
                'sqlalchemy',
                'psycopg2-binary',
                'google-cloud-sql-connector'
            ]
            
            missing_modules = []
            for module in required_modules:
                try:
                    __import__(module.replace('-', '_'))
                except ImportError:
                    missing_modules.append(module)
            
            if missing_modules:
                error_msg = f"Missing required modules: {', '.join(missing_modules)}"
                self.logger.error(error_msg)
                self.migration_stats["errors"].append(error_msg)
                return False
            
            # Check configuration
            if not self.config.source_db_config:
                error_msg = "Source database configuration is missing"
                self.logger.error(error_msg)
                self.migration_stats["errors"].append(error_msg)
                return False
            
            if not self.config.target_db_config:
                error_msg = "Target database configuration is missing"
                self.logger.error(error_msg)
                self.migration_stats["errors"].append(error_msg)
                return False
            
            # Check directories
            required_dirs = [
                self.config.export_dir,
                self.config.log_dir,
                self.config.backup_dir
            ]
            
            for directory in required_dirs:
                if not os.path.exists(directory):
                    try:
                        os.makedirs(directory, exist_ok=True)
                    except Exception as e:
                        error_msg = f"Failed to create directory {directory}: {str(e)}"
                        self.logger.error(error_msg)
                        self.migration_stats["errors"].append(error_msg)
                        return False
            
            self.logger.info("Prerequisites validation passed")
            return True
            
        except Exception as e:
            error_msg = f"Prerequisites validation failed: {str(e)}"
            self.logger.error(error_msg)
            self.migration_stats["errors"].append(error_msg)
            return False
    
    def export_data(self) -> bool:
        """
        Export data from local database.
        
        Returns:
            True if export successful, False otherwise
        """
        self.logger.info("Starting data export...")
        
        try:
            exporter = LocalDataExporter(self.config)
            
            # Perform export
            success = exporter.export_all_data()
            
            if success:
                self.migration_stats["steps_completed"].append("export")
                self.migration_stats["export_stats"] = exporter.export_stats
                self.logger.info("Data export completed successfully")
                return True
            else:
                self.migration_stats["steps_failed"].append("export")
                self.migration_stats["errors"].extend(exporter.export_stats.get("errors", []))
                self.logger.error("Data export failed")
                return False
                
        except Exception as e:
            error_msg = f"Data export failed: {str(e)}"
            self.logger.error(error_msg)
            self.migration_stats["steps_failed"].append("export")
            self.migration_stats["errors"].append(error_msg)
            return False
        finally:
            if 'exporter' in locals():
                exporter.close_connections()
    
    def import_data(self) -> bool:
        """
        Import data to Cloud SQL.
        
        Returns:
            True if import successful, False otherwise
        """
        self.logger.info("Starting data import...")
        
        try:
            importer = CloudSQLImporter(self.config)
            
            # Perform import
            success = importer.import_all_data()
            
            if success:
                self.migration_stats["steps_completed"].append("import")
                self.migration_stats["import_stats"] = importer.import_stats
                self.logger.info("Data import completed successfully")
                return True
            else:
                self.migration_stats["steps_failed"].append("import")
                self.migration_stats["errors"].extend(importer.import_stats.get("errors", []))
                self.logger.error("Data import failed")
                return False
                
        except Exception as e:
            error_msg = f"Data import failed: {str(e)}"
            self.logger.error(error_msg)
            self.migration_stats["steps_failed"].append("import")
            self.migration_stats["errors"].append(error_msg)
            return False
        finally:
            if 'importer' in locals():
                importer.close_connections()
    
    def verify_migration(self) -> bool:
        """
        Verify migration integrity.
        
        Returns:
            True if verification successful, False otherwise
        """
        self.logger.info("Starting migration verification...")
        
        try:
            verifier = MigrationVerifier(self.config)
            
            # Perform verification
            success = verifier.verify_migration()
            
            if success:
                self.migration_stats["steps_completed"].append("verification")
                self.migration_stats["verification_stats"] = verifier.verification_stats
                self.logger.info("Migration verification completed successfully")
                return True
            else:
                self.migration_stats["steps_failed"].append("verification")
                self.migration_stats["errors"].extend(verifier.verification_stats.get("errors", []))
                self.logger.error("Migration verification failed")
                return False
                
        except Exception as e:
            error_msg = f"Migration verification failed: {str(e)}"
            self.logger.error(error_msg)
            self.migration_stats["steps_failed"].append("verification")
            self.migration_stats["errors"].append(error_msg)
            return False
        finally:
            if 'verifier' in locals():
                verifier.close_connections()
    
    def rollback_migration(self, rollback_type: str = "drop") -> bool:
        """
        Rollback migration if needed.
        
        Args:
            rollback_type: Type of rollback ("drop", "truncate", "restore")
            
        Returns:
            True if rollback successful, False otherwise
        """
        self.logger.info(f"Starting migration rollback (type: {rollback_type})...")
        
        try:
            rollback_manager = MigrationRollback(self.config)
            
            # Perform rollback
            success = rollback_manager.rollback_migration(rollback_type)
            
            if success:
                self.migration_stats["steps_completed"].append("rollback")
                self.logger.info("Migration rollback completed successfully")
                return True
            else:
                self.migration_stats["steps_failed"].append("rollback")
                self.migration_stats["errors"].extend(rollback_manager.rollback_stats.get("errors", []))
                self.logger.error("Migration rollback failed")
                return False
                
        except Exception as e:
            error_msg = f"Migration rollback failed: {str(e)}"
            self.logger.error(error_msg)
            self.migration_stats["steps_failed"].append("rollback")
            self.migration_stats["errors"].append(error_msg)
            return False
        finally:
            if 'rollback_manager' in locals():
                rollback_manager.close_connections()
    
    def create_migration_report(self) -> str:
        """
        Create migration report file.
        
        Returns:
            Path to report file
        """
        try:
            report = {
                "migration_statistics": self.migration_stats,
                "configuration": self.config.to_dict(),
                "tables_migrated": self.config.get_table_migration_order(),
                "sqlite_tables": self.config.get_sqlite_table_migration_order()
            }
            
            report_file = os.path.join(self.config.log_dir, "migration_report.json")
            with open(report_file, 'w', encoding='utf-8') as jsonfile:
                json.dump(report, jsonfile, indent=2, default=str)
            
            self.logger.info(f"Migration report created: {report_file}")
            return report_file
            
        except Exception as e:
            self.logger.error(f"Failed to create migration report: {str(e)}")
            return ""
    
    def migrate(self, skip_verification: bool = False, auto_rollback: bool = False) -> bool:
        """
        Perform complete migration process.
        
        Args:
            skip_verification: Whether to skip verification step
            auto_rollback: Whether to automatically rollback on failure
            
        Returns:
            True if migration successful, False otherwise
        """
        self.logger.info("Starting Cloud SQL migration for KawKawTrack")
        self.migration_stats["start_time"] = datetime.now().isoformat()
        self.migration_stats["status"] = MigrationStatus.IN_PROGRESS
        
        try:
            # Step 1: Validate prerequisites
            if not self.validate_prerequisites():
                self.migration_stats["status"] = MigrationStatus.FAILED
                return False
            
            # Step 2: Export data
            if not self.export_data():
                self.migration_stats["status"] = MigrationStatus.FAILED
                if auto_rollback:
                    self.rollback_migration()
                return False
            
            # Step 3: Import data
            if not self.import_data():
                self.migration_stats["status"] = MigrationStatus.FAILED
                if auto_rollback:
                    self.rollback_migration()
                return False
            
            # Step 4: Verify migration (optional)
            if not skip_verification:
                if not self.verify_migration():
                    self.migration_stats["status"] = MigrationStatus.FAILED
                    if auto_rollback:
                        self.rollback_migration()
                    return False
            else:
                self.logger.info("Skipping verification step as requested")
                self.migration_stats["steps_completed"].append("verification_skipped")
            
            # Migration completed successfully
            self.migration_stats["status"] = MigrationStatus.COMPLETED
            self.migration_stats["end_time"] = datetime.now().isoformat()
            
            # Create migration report
            report_file = self.create_migration_report()
            
            self.logger.info("Cloud SQL migration completed successfully!")
            self.logger.info(f"Migration report: {report_file}")
            
            return True
            
        except Exception as e:
            error_msg = f"Migration failed: {str(e)}"
            self.logger.error(error_msg)
            self.migration_stats["status"] = MigrationStatus.FAILED
            self.migration_stats["errors"].append(error_msg)
            self.migration_stats["end_time"] = datetime.now().isoformat()
            
            if auto_rollback:
                self.logger.info("Performing automatic rollback due to migration failure")
                self.rollback_migration()
            
            return False
    
    def print_summary(self):
        """Print migration summary."""
        print("\n" + "="*60)
        print("MIGRATION SUMMARY")
        print("="*60)
        print(f"Status: {self.migration_stats['status']}")
        print(f"Start Time: {self.migration_stats['start_time']}")
        print(f"End Time: {self.migration_stats['end_time']}")
        print(f"Steps Completed: {', '.join(self.migration_stats['steps_completed'])}")
        
        if self.migration_stats['steps_failed']:
            print(f"Steps Failed: {', '.join(self.migration_stats['steps_failed'])}")
        
        if self.migration_stats['errors']:
            print(f"Errors: {len(self.migration_stats['errors'])}")
            for error in self.migration_stats['errors'][:5]:  # Show first 5 errors
                print(f"  - {error}")
            if len(self.migration_stats['errors']) > 5:
                print(f"  ... and {len(self.migration_stats['errors']) - 5} more errors")
        
        # Export statistics
        if self.migration_stats['export_stats']:
            stats = self.migration_stats['export_stats']
            print(f"\nExport Statistics:")
            print(f"  - Tables processed: {stats.get('tables_processed', 0)}")
            print(f"  - Records exported: {stats.get('exported_records', 0)}")
        
        # Import statistics
        if self.migration_stats['import_stats']:
            stats = self.migration_stats['import_stats']
            print(f"\nImport Statistics:")
            print(f"  - Tables processed: {stats.get('tables_processed', 0)}")
            print(f"  - Records imported: {stats.get('imported_records', 0)}")
            print(f"  - Records failed: {stats.get('failed_records', 0)}")
        
        # Verification statistics
        if self.migration_stats['verification_stats']:
            stats = self.migration_stats['verification_stats']
            print(f"\nVerification Statistics:")
            print(f"  - Tables verified: {stats.get('tables_verified', 0)}")
            print(f"  - Tables passed: {stats.get('tables_passed', 0)}")
            print(f"  - Tables failed: {stats.get('tables_failed', 0)}")
        
        print("="*60)

def main():
    """Main function to run the migration process."""
    parser = argparse.ArgumentParser(description="Migrate KawKawTrack database to Cloud SQL")
    parser.add_argument(
        "--skip-verification", 
        action="store_true",
        help="Skip verification step after migration"
    )
    parser.add_argument(
        "--auto-rollback", 
        action="store_true",
        help="Automatically rollback on migration failure"
    )
    parser.add_argument(
        "--dry-run", 
        action="store_true",
        help="Perform a dry run without making changes"
    )
    parser.add_argument(
        "--rollback-only", 
        action="store_true",
        help="Only perform rollback operation"
    )
    parser.add_argument(
        "--rollback-type", 
        choices=["drop", "truncate", "restore"], 
        default="drop",
        help="Type of rollback to perform"
    )
    
    args = parser.parse_args()
    
    print("🚀 KawKawTrack Cloud SQL Migration")
    print("="*50)
    
    # Create migration orchestrator
    migration = CloudSQLMigration()
    
    if args.dry_run:
        migration.config.dry_run = True
        print("🔍 Running in dry-run mode - no changes will be made")
    
    try:
        if args.rollback_only:
            # Perform rollback only
            print(f"🔄 Performing rollback (type: {args.rollback_type})...")
            success = migration.rollback_migration(args.rollback_type)
        else:
            # Perform full migration
            print("📦 Starting migration process...")
            success = migration.migrate(args.skip_verification, args.auto_rollback)
        
        # Print summary
        migration.print_summary()
        
        if success:
            print("\n✅ Operation completed successfully!")
            return 0
        else:
            print("\n❌ Operation failed!")
            print(f"📄 Check log file for details: {migration.config.get_log_file_path('migration')}")
            return 1
    
    except KeyboardInterrupt:
        print("\n⚠️  Migration interrupted by user")
        return 1
    except Exception as e:
        print(f"\n❌ Migration process failed with error: {str(e)}")
        return 1

if __name__ == "__main__":
    sys.exit(main())