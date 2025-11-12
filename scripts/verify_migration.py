"""
Migration Verification Script for KawKawTrack

This script verifies data integrity after migration from local PostgreSQL to Cloud SQL.
It performs row count comparisons, data sampling, and integrity checks.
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

class MigrationVerifier:
    """Verifier for database migration integrity."""
    
    def __init__(self, config=None):
        """
        Initialize the migration verifier.
        
        Args:
            config: Migration configuration (optional)
        """
        self.config = config or migration_config
        self.source_engine = None
        self.target_engine = None
        self.logger = self._setup_logger()
        self.verification_stats = {
            "tables_verified": 0,
            "tables_passed": 0,
            "tables_failed": 0,
            "total_records_source": 0,
            "total_records_target": 0,
            "data_integrity_issues": 0,
            "start_time": None,
            "end_time": None,
            "errors": [],
            "verification_results": {}
        }
    
    def _setup_logger(self) -> logging.Logger:
        """Set up logging for the verification process."""
        logger = logging.getLogger("migration_verifier")
        logger.setLevel(logging.INFO)
        
        # Create log file
        log_file = self.config.get_log_file_path("verification")
        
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
    
    def connect_source_database(self) -> bool:
        """
        Connect to source database (local PostgreSQL).
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            db_config = self.config.source_db_config
            self.source_engine = create_engine(
                db_config["url"],
                **db_config["pool_config"],
                connect_args=db_config["connection_args"]
            )
            
            # Test connection
            with self.source_engine.connect() as conn:
                result = conn.execute(text("SELECT 1"))
                result.fetchone()
            
            self.logger.info("Successfully connected to source database")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to connect to source database: {str(e)}")
            self.verification_stats["errors"].append(f"Source database connection failed: {str(e)}")
            return False
    
    def connect_target_database(self) -> bool:
        """
        Connect to target database (Cloud SQL).
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            db_config = self.config.target_db_config
            
            # Use Cloud SQL connector if available
            try:
                from backend.utils.cloudsql_connector import CloudSQLConnector
                connector = CloudSQLConnector()
                self.target_engine = connector.get_engine()
                self.logger.info("Connected to target database using CloudSQLConnector")
            except ImportError:
                # Fallback to direct connection
                self.target_engine = create_engine(
                    db_config["url"],
                    **db_config["pool_config"],
                    connect_args=db_config["connection_args"]
                )
                self.logger.info("Connected to target database using direct connection")
            
            # Test connection
            with self.target_engine.connect() as conn:
                result = conn.execute(text("SELECT 1"))
                result.fetchone()
            
            self.logger.info("Successfully connected to target database")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to connect to target database: {str(e)}")
            self.verification_stats["errors"].append(f"Target database connection failed: {str(e)}")
            return False
    
    def get_table_row_count(self, engine, table_name: str) -> int:
        """
        Get row count for a table.
        
        Args:
            engine: SQLAlchemy engine
            table_name: Name of the table
            
        Returns:
            Row count
        """
        try:
            with engine.connect() as conn:
                result = conn.execute(text(f"SELECT COUNT(*) FROM {table_name}"))
                return result.scalar()
        except Exception as e:
            self.logger.error(f"Failed to get row count for {table_name}: {str(e)}")
            return -1
    
    def verify_table_row_counts(self, table_name: str) -> Tuple[bool, Dict[str, Any]]:
        """
        Verify row counts between source and target tables.
        
        Args:
            table_name: Name of the table
            
        Returns:
            Tuple of (verification_passed, result_details)
        """
        try:
            # Get row counts
            source_count = self.get_table_row_count(self.source_engine, table_name)
            target_count = self.get_table_row_count(self.target_engine, table_name)
            
            result = {
                "table_name": table_name,
                "source_count": source_count,
                "target_count": target_count,
                "count_match": source_count == target_count,
                "difference": abs(source_count - target_count) if source_count >= 0 and target_count >= 0 else -1
            }
            
            if source_count == -1 or target_count == -1:
                result["status"] = "error"
                result["message"] = "Failed to get row counts"
            elif source_count == target_count:
                result["status"] = "passed"
                result["message"] = "Row counts match"
            else:
                result["status"] = "failed"
                result["message"] = f"Row count mismatch: {source_count} vs {target_count}"
            
            return result["status"] == "passed", result
            
        except Exception as e:
            self.logger.error(f"Failed to verify row counts for {table_name}: {str(e)}")
            return False, {
                "table_name": table_name,
                "status": "error",
                "message": f"Verification failed: {str(e)}"
            }
    
    def sample_table_data(self, engine, table_name: str, sample_size: int = 10) -> List[Dict[str, Any]]:
        """
        Sample data from a table for comparison.
        
        Args:
            engine: SQLAlchemy engine
            table_name: Name of the table
            sample_size: Number of records to sample
            
        Returns:
            List of sampled records
        """
        try:
            with engine.connect() as conn:
                # Get primary key column
                inspector = inspect(engine)
                pk_columns = inspector.get_pk_constraint(table_name)["constrained_columns"]
                order_by = pk_columns[0] if pk_columns else "1"
                
                # Sample data
                query = text(f"""
                    SELECT * FROM {table_name} 
                    ORDER BY {order_by} 
                    LIMIT :sample_size
                """)
                
                result = conn.execute(query, {"sample_size": sample_size})
                columns = result.keys()
                rows = result.fetchall()
                
                # Convert to list of dictionaries
                sampled_data = []
                for row in rows:
                    row_dict = dict(zip(columns, row))
                    # Convert non-serializable objects to strings
                    for key, value in row_dict.items():
                        if not isinstance(value, (str, int, float, bool, type(None))):
                            row_dict[key] = str(value)
                    sampled_data.append(row_dict)
                
                return sampled_data
                
        except Exception as e:
            self.logger.error(f"Failed to sample data from {table_name}: {str(e)}")
            return []
    
    def verify_table_data_integrity(self, table_name: str, sample_size: int = 10) -> Tuple[bool, Dict[str, Any]]:
        """
        Verify data integrity between source and target tables.
        
        Args:
            table_name: Name of the table
            sample_size: Number of records to sample
            
        Returns:
            Tuple of (verification_passed, result_details)
        """
        try:
            # Sample data from both databases
            source_samples = self.sample_table_data(self.source_engine, table_name, sample_size)
            target_samples = self.sample_table_data(self.target_engine, table_name, sample_size)
            
            result = {
                "table_name": table_name,
                "sample_size": sample_size,
                "source_sample_count": len(source_samples),
                "target_sample_count": len(target_samples),
                "data_integrity_issues": []
            }
            
            if len(source_samples) == 0 and len(target_samples) == 0:
                result["status"] = "passed"
                result["message"] = "Table is empty in both databases"
                return True, result
            
            # Compare sample data
            issues_found = 0
            for i in range(min(len(source_samples), len(target_samples))):
                source_record = source_samples[i]
                target_record = target_samples[i]
                
                # Compare records
                record_issues = []
                for key in source_record.keys():
                    if key not in target_record:
                        record_issues.append(f"Missing column '{key}' in target")
                    elif source_record[key] != target_record[key]:
                        record_issues.append(f"Column '{key}' mismatch: {source_record[key]} vs {target_record[key]}")
                
                if record_issues:
                    issues_found += 1
                    result["data_integrity_issues"].append({
                        "record_index": i,
                        "issues": record_issues
                    })
            
            result["issues_found"] = issues_found
            
            if issues_found == 0:
                result["status"] = "passed"
                result["message"] = "Data integrity verified"
            else:
                result["status"] = "failed"
                result["message"] = f"Found {issues_found} records with integrity issues"
            
            return result["status"] == "passed", result
            
        except Exception as e:
            self.logger.error(f"Failed to verify data integrity for {table_name}: {str(e)}")
            return False, {
                "table_name": table_name,
                "status": "error",
                "message": f"Data integrity verification failed: {str(e)}"
            }
    
    def verify_foreign_key_constraints(self, table_name: str) -> Tuple[bool, Dict[str, Any]]:
        """
        Verify foreign key constraints in the target database.
        
        Args:
            table_name: Name of the table
            
        Returns:
            Tuple of (verification_passed, result_details)
        """
        try:
            # Get foreign key constraints
            inspector = inspect(self.target_engine)
            foreign_keys = inspector.get_foreign_keys(table_name)
            
            result = {
                "table_name": table_name,
                "foreign_key_count": len(foreign_keys),
                "constraint_violations": [],
                "status": "passed"
            }
            
            # Check each foreign key constraint
            for fk in foreign_keys:
                constrained_columns = fk["constrained_columns"]
                referred_table = fk["referred_table"]
                referred_columns = fk["referred_columns"]
                
                # Check for orphaned records
                for i, col in enumerate(constrained_columns):
                    query = text(f"""
                        SELECT COUNT(*) FROM {table_name} t
                        LEFT JOIN {referred_table} r ON t.{col} = r.{referred_columns[i]}
                        WHERE t.{col} IS NOT NULL AND r.{referred_columns[i]} IS NULL
                    """)
                    
                    with self.target_engine.connect() as conn:
                        orphaned_count = conn.execute(query).scalar()
                    
                    if orphaned_count > 0:
                        result["constraint_violations"].append({
                            "constraint": f"{table_name}.{col} -> {referred_table}.{referred_columns[i]}",
                            "orphaned_records": orphaned_count
                        })
                        result["status"] = "failed"
            
            if result["status"] == "passed":
                result["message"] = "Foreign key constraints verified"
            else:
                result["message"] = f"Found {len(result['constraint_violations'])} foreign key violations"
            
            return result["status"] == "passed", result
            
        except Exception as e:
            self.logger.error(f"Failed to verify foreign key constraints for {table_name}: {str(e)}")
            return False, {
                "table_name": table_name,
                "status": "error",
                "message": f"Foreign key verification failed: {str(e)}"
            }
    
    def verify_table(self, table_name: str) -> Dict[str, Any]:
        """
        Perform comprehensive verification for a table.
        
        Args:
            table_name: Name of the table
            
        Returns:
            Verification result dictionary
        """
        self.logger.info(f"Verifying table: {table_name}")
        
        table_result = {
            "table_name": table_name,
            "verifications": {},
            "overall_status": "passed"
        }
        
        # Verify row counts
        count_passed, count_result = self.verify_table_row_counts(table_name)
        table_result["verifications"]["row_count"] = count_result
        
        # Verify data integrity
        integrity_passed, integrity_result = self.verify_table_data_integrity(table_name)
        table_result["verifications"]["data_integrity"] = integrity_result
        
        # Verify foreign key constraints
        fk_passed, fk_result = self.verify_foreign_key_constraints(table_name)
        table_result["verifications"]["foreign_keys"] = fk_result
        
        # Determine overall status
        if not (count_passed and integrity_passed and fk_passed):
            table_result["overall_status"] = "failed"
        
        # Update statistics
        self.verification_stats["total_records_source"] += count_result.get("source_count", 0)
        self.verification_stats["total_records_target"] += count_result.get("target_count", 0)
        
        if table_result["overall_status"] == "failed":
            self.verification_stats["tables_failed"] += 1
            self.verification_stats["data_integrity_issues"] += 1
        else:
            self.verification_stats["tables_passed"] += 1
        
        self.verification_stats["tables_verified"] += 1
        self.verification_stats["verification_results"][table_name] = table_result
        
        return table_result
    
    def verify_all_tables(self) -> bool:
        """
        Verify all migrated tables.
        
        Returns:
            True if all verifications passed, False otherwise
        """
        if not self.source_engine or not self.target_engine:
            if not self.connect_source_database() or not self.connect_target_database():
                return False
        
        try:
            tables_to_verify = self.config.get_table_migration_order()
            
            for table_name in tables_to_verify:
                # Check if table exists in both databases
                source_inspector = inspect(self.source_engine)
                target_inspector = inspect(self.target_engine)
                
                if table_name not in source_inspector.get_table_names():
                    self.logger.warning(f"Table {table_name} not found in source database")
                    continue
                
                if table_name not in target_inspector.get_table_names():
                    self.logger.error(f"Table {table_name} not found in target database")
                    self.verification_stats["tables_failed"] += 1
                    continue
                
                # Verify table
                self.verify_table(table_name)
            
            # Determine overall success
            all_passed = self.verification_stats["tables_failed"] == 0
            
            self.logger.info(f"Verification completed. Tables verified: {self.verification_stats['tables_verified']}")
            self.logger.info(f"Tables passed: {self.verification_stats['tables_passed']}")
            self.logger.info(f"Tables failed: {self.verification_stats['tables_failed']}")
            
            return all_passed
            
        except Exception as e:
            self.logger.error(f"Table verification failed: {str(e)}")
            self.verification_stats["errors"].append(f"Table verification failed: {str(e)}")
            return False
    
    def create_verification_report(self) -> str:
        """
        Create verification report file.
        
        Returns:
            Path to report file
        """
        try:
            report = {
                "verification_version": "1.0.0",
                "verification_date": datetime.now().isoformat(),
                "source_database": self.config.source_db_config,
                "target_database": self.config.target_db_config,
                "verification_statistics": self.verification_stats,
                "configuration": self.config.to_dict()
            }
            
            report_file = os.path.join(self.config.log_dir, "verification_report.json")
            with open(report_file, 'w', encoding='utf-8') as jsonfile:
                json.dump(report, jsonfile, indent=2, default=str)
            
            self.logger.info(f"Verification report created: {report_file}")
            return report_file
            
        except Exception as e:
            self.logger.error(f"Failed to create verification report: {str(e)}")
            return ""
    
    def verify_migration(self) -> bool:
        """
        Perform complete migration verification.
        
        Returns:
            True if verification successful, False otherwise
        """
        self.logger.info("Starting migration verification")
        self.verification_stats["start_time"] = datetime.now().isoformat()
        
        try:
            # Verify all tables
            verification_passed = self.verify_all_tables()
            
            # Create verification report
            report_file = self.create_verification_report()
            
            self.verification_stats["end_time"] = datetime.now().isoformat()
            
            # Log final results
            self.logger.info("Migration verification completed")
            self.logger.info(f"Overall status: {'PASSED' if verification_passed else 'FAILED'}")
            self.logger.info(f"Tables verified: {self.verification_stats['tables_verified']}")
            self.logger.info(f"Tables passed: {self.verification_stats['tables_passed']}")
            self.logger.info(f"Tables failed: {self.verification_stats['tables_failed']}")
            self.logger.info(f"Source records: {self.verification_stats['total_records_source']}")
            self.logger.info(f"Target records: {self.verification_stats['total_records_target']}")
            
            if self.verification_stats["errors"]:
                self.logger.warning("Verification completed with errors:")
                for error in self.verification_stats["errors"]:
                    self.logger.warning(f"  - {error}")
            
            return verification_passed
            
        except Exception as e:
            self.logger.error(f"Migration verification failed: {str(e)}")
            self.verification_stats["errors"].append(f"Verification failed: {str(e)}")
            self.verification_stats["end_time"] = datetime.now().isoformat()
            return False
    
    def close_connections(self):
        """Close database connections."""
        if self.source_engine:
            self.source_engine.dispose()
            self.logger.info("Source database connection closed")
        
        if self.target_engine:
            self.target_engine.dispose()
            self.logger.info("Target database connection closed")

def main():
    """Main function to run the verification process."""
    print("Starting migration verification for KawKawTrack...")
    
    # Create verifier
    verifier = MigrationVerifier()
    
    try:
        # Perform verification
        success = verifier.verify_migration()
        
        if success:
            print("✅ Migration verification completed successfully!")
            print(f"📊 Verification statistics:")
            print(f"   - Tables verified: {verifier.verification_stats['tables_verified']}")
            print(f"   - Tables passed: {verifier.verification_stats['tables_passed']}")
            print(f"   - Tables failed: {verifier.verification_stats['tables_failed']}")
            print(f"   - Source records: {verifier.verification_stats['total_records_source']}")
            print(f"   - Target records: {verifier.verification_stats['total_records_target']}")
        else:
            print("❌ Migration verification failed!")
            print(f"📄 Check log file for details: {verifier.config.get_log_file_path('verification')}")
            return 1
    
    except Exception as e:
        print(f"❌ Verification process failed with error: {str(e)}")
        return 1
    
    finally:
        verifier.close_connections()
    
    return 0

if __name__ == "__main__":
    sys.exit(main())