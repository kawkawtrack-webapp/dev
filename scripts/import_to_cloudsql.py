"""
Import to Cloud SQL Script for KawKawTrack Migration

This script imports exported data into Google Cloud SQL PostgreSQL database.
It supports batch processing, data validation, foreign key handling, and detailed logging.
"""

import os
import sys
import csv
import json
import logging
import time
from datetime import datetime
from typing import Dict, List, Any, Optional, Tuple
import sqlalchemy
from sqlalchemy import create_engine, text, inspect, MetaData, Table
from sqlalchemy.exc import SQLAlchemyError, OperationalError, IntegrityError
from sqlalchemy.orm import sessionmaker

# Add parent directory to path to import migration config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.migration_config import (
    migration_config, 
    POSTGRESQL_TABLES, 
    SQLITE_TABLES,
    MigrationStatus,
    ERROR_MESSAGES,
    SUCCESS_MESSAGES,
    DATA_TYPE_MAPPINGS,
    COLUMN_TRANSFORMATIONS
)

class CloudSQLImporter:
    """Importer for Cloud SQL PostgreSQL database."""
    
    def __init__(self, config=None):
        """
        Initialize the data importer.
        
        Args:
            config: Migration configuration (optional)
        """
        self.config = config or migration_config
        self.cloudsql_engine = None
        self.logger = self._setup_logger()
        self.import_stats = {
            "total_records": 0,
            "imported_records": 0,
            "failed_records": 0,
            "tables_processed": 0,
            "start_time": None,
            "end_time": None,
            "errors": []
        }
    
    def _setup_logger(self) -> logging.Logger:
        """Set up logging for the import process."""
        logger = logging.getLogger("cloudsql_importer")
        logger.setLevel(logging.INFO)
        
        # Create log file
        log_file = self.config.get_log_file_path("import")
        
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
            self.import_stats["errors"].append(f"Cloud SQL connection failed: {str(e)}")
            return False
    
    def create_table_from_schema(self, schema: Dict[str, Any]) -> bool:
        """
        Create table in Cloud SQL from schema.
        
        Args:
            schema: Table schema dictionary
            
        Returns:
            True if table created successfully, False otherwise
        """
        try:
            table_name = schema["table_name"]
            columns = schema["columns"]
            
            # Build CREATE TABLE statement
            column_definitions = []
            primary_keys = []
            
            for column in columns:
                col_name = column["name"]
                col_type = column["type"].__class__.__name__.upper()
                
                # Map data types
                if hasattr(column["type"], "length"):
                    col_type = f"VARCHAR({column['type'].length})"
                elif hasattr(column["type"], "precision") and hasattr(column["type"], "scale"):
                    col_type = f"DECIMAL({column['type'].precision}, {column['type'].scale})"
                else:
                    col_type = DATA_TYPE_MAPPINGS.get(col_type.lower(), col_type)
                
                # Handle nullable
                nullable = "NULL" if column.get("nullable", True) else "NOT NULL"
                
                # Handle default values
                default = ""
                if column.get("default") is not None:
                    default_val = column["default"]
                    if callable(default_val):
                        default = ""
                    else:
                        default = f"DEFAULT {default_val}"
                
                column_def = f"{col_name} {col_type} {nullable} {default}".strip()
                column_definitions.append(column_def)
                
                # Check for primary key
                if column.get("primary_key", False):
                    primary_keys.append(col_name)
            
            # Add primary key constraint
            if primary_keys:
                pk_constraint = f", PRIMARY KEY ({', '.join(primary_keys)})"
                column_definitions.append(pk_constraint)
            
            # Create table
            create_table_sql = f"""
                CREATE TABLE IF NOT EXISTS {table_name} (
                    {', '.join(column_definitions)}
                )
            """
            
            with self.cloudsql_engine.connect() as conn:
                conn.execute(text(create_table_sql))
                conn.commit()
            
            self.logger.info(f"Successfully created table: {table_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to create table {schema['table_name']}: {str(e)}")
            self.import_stats["errors"].append(f"Table creation failed: {str(e)}")
            return False
    
    def load_table_schema(self, schema_file: str) -> Optional[Dict[str, Any]]:
        """
        Load table schema from JSON file.
        
        Args:
            schema_file: Path to schema file
            
        Returns:
            Schema dictionary or None if failed
        """
        try:
            with open(schema_file, 'r', encoding='utf-8') as f:
                schema = json.load(f)
            return schema
        except Exception as e:
            self.logger.error(f"Failed to load schema from {schema_file}: {str(e)}")
            return None
    
    def import_table_from_csv(self, table_name: str, csv_file: str, batch_size: Optional[int] = None) -> bool:
        """
        Import table data from CSV file.
        
        Args:
            table_name: Name of the table
            csv_file: Path to CSV file
            batch_size: Number of records per batch
            
        Returns:
            True if import successful, False otherwise
        """
        try:
            batch_size = batch_size or self.config.batch_size
            
            if not os.path.exists(csv_file):
                self.logger.error(f"CSV file not found: {csv_file}")
                return False
            
            # Count total records
            with open(csv_file, 'r', encoding='utf-8') as f:
                total_records = sum(1 for line in f) - 1  # Subtract header row
            
            if total_records <= 0:
                self.logger.warning(f"No records to import in {csv_file}")
                return True
            
            self.logger.info(f"Importing {total_records} records into {table_name}")
            
            imported_count = 0
            failed_count = 0
            
            with open(csv_file, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                
                # Prepare batch data
                batch_data = []
                
                for row_num, row in enumerate(reader, 1):
                    try:
                        # Transform row data
                        transformed_row = self._transform_row_data(table_name, row)
                        batch_data.append(transformed_row)
                        
                        # Process batch
                        if len(batch_data) >= batch_size:
                            batch_imported, batch_failed = self._import_batch(table_name, batch_data)
                            imported_count += batch_imported
                            failed_count += batch_failed
                            batch_data = []
                            
                            self.logger.info(f"Progress: {imported_count + failed_count}/{total_records} records processed")
                        
                    except Exception as e:
                        self.logger.error(f"Error processing row {row_num} in {table_name}: {str(e)}")
                        failed_count += 1
                
                # Process remaining batch
                if batch_data:
                    batch_imported, batch_failed = self._import_batch(table_name, batch_data)
                    imported_count += batch_imported
                    failed_count += batch_failed
            
            self.logger.info(f"Import completed for {table_name}: {imported_count} imported, {failed_count} failed")
            self.import_stats["imported_records"] += imported_count
            self.import_stats["failed_records"] += failed_count
            self.import_stats["total_records"] += total_records
            
            return failed_count == 0
            
        except Exception as e:
            self.logger.error(f"Failed to import table {table_name}: {str(e)}")
            self.import_stats["errors"].append(f"Table {table_name} import failed: {str(e)}")
            return False
    
    def _transform_row_data(self, table_name: str, row: Dict[str, str]) -> Dict[str, Any]:
        """
        Transform row data for Cloud SQL compatibility.
        
        Args:
            table_name: Name of the table
            row: Row data dictionary
            
        Returns:
            Transformed row data
        """
        transformed_row = {}
        
        for column_name, value in row.items():
            # Handle empty strings
            if value == "" or value is None:
                transformed_row[column_name] = None
                continue
            
            # Apply table-specific transformations
            table_transforms = COLUMN_TRANSFORMATIONS.get(table_name, {})
            if column_name in table_transforms:
                column_name = table_transforms[column_name]
            
            # Handle JSON data
            if value.startswith('{') or value.startswith('['):
                try:
                    transformed_row[column_name] = json.loads(value)
                except json.JSONDecodeError:
                    transformed_row[column_name] = value
            else:
                transformed_row[column_name] = value
        
        return transformed_row
    
    def _import_batch(self, table_name: str, batch_data: List[Dict[str, Any]]) -> Tuple[int, int]:
        """
        Import a batch of data into the table.
        
        Args:
            table_name: Name of the table
            batch_data: List of row data dictionaries
            
        Returns:
            Tuple of (imported_count, failed_count)
        """
        imported_count = 0
        failed_count = 0
        
        try:
            with self.cloudsql_engine.connect() as conn:
                for row in batch_data:
                    try:
                        # Build INSERT statement
                        columns = list(row.keys())
                        placeholders = [f":{col}" for col in columns]
                        
                        insert_sql = f"""
                            INSERT INTO {table_name} ({', '.join(columns)})
                            VALUES ({', '.join(placeholders)})
                        """
                        
                        # Handle ID preservation if enabled
                        if self.config.preserve_ids and 'id' in columns:
                            # Disable ID generation for this batch
                            conn.execute(text("SET session_replication_role = replica;"))
                        
                        conn.execute(text(insert_sql), row)
                        imported_count += 1
                        
                    except IntegrityError as e:
                        self.logger.warning(f"Integrity error for row in {table_name}: {str(e)}")
                        failed_count += 1
                    except Exception as e:
                        self.logger.error(f"Error importing row to {table_name}: {str(e)}")
                        failed_count += 1
                
                conn.commit()
                
                # Reset replication role
                if self.config.preserve_ids and 'id' in batch_data[0]:
                    conn.execute(text("SET session_replication_role = DEFAULT;"))
                    conn.commit()
        
        except Exception as e:
            self.logger.error(f"Batch import failed for {table_name}: {str(e)}")
            failed_count += len(batch_data)
        
        return imported_count, failed_count
    
    def import_postgresql_tables(self) -> bool:
        """
        Import all PostgreSQL tables from exported files.
        
        Returns:
            True if import successful, False otherwise
        """
        if not self.cloudsql_engine:
            if not self.connect_cloudsql():
                return False
        
        try:
            tables_to_import = self.config.get_table_migration_order()
            imported_tables = []
            
            for table_name in tables_to_import:
                self.logger.info(f"Starting import for PostgreSQL table: {table_name}")
                
                # Find schema and data files
                schema_file = self._find_export_file(table_name, "schema")
                data_file = self._find_export_file(table_name, "csv")
                
                if not schema_file:
                    self.logger.error(f"Schema file not found for table {table_name}")
                    continue
                
                if not data_file:
                    self.logger.error(f"Data file not found for table {table_name}")
                    continue
                
                # Load and create table schema
                schema = self.load_table_schema(schema_file)
                if not schema:
                    self.logger.error(f"Failed to load schema for {table_name}")
                    continue
                
                if not self.create_table_from_schema(schema):
                    self.logger.error(f"Failed to create table {table_name}")
                    continue
                
                # Import data
                if not self.import_table_from_csv(table_name, data_file):
                    self.logger.error(f"Failed to import data for {table_name}")
                    continue
                
                imported_tables.append({
                    "table_name": table_name,
                    "schema_file": schema_file,
                    "data_file": data_file,
                    "status": MigrationStatus.COMPLETED
                })
                
                self.import_stats["tables_processed"] += 1
            
            self.logger.info(f"PostgreSQL import completed. Imported {len(imported_tables)} tables")
            return len(imported_tables) > 0
            
        except Exception as e:
            self.logger.error(f"PostgreSQL import failed: {str(e)}")
            self.import_stats["errors"].append(f"PostgreSQL import failed: {str(e)}")
            return False
    
    def _find_export_file(self, table_name: str, file_type: str) -> Optional[str]:
        """
        Find exported file for a table.
        
        Args:
            table_name: Name of the table
            file_type: Type of file ("schema" or "csv")
            
        Returns:
            Path to file or None if not found
        """
        try:
            export_dir = self.config.export_dir
            
            if file_type == "schema":
                pattern = f"{table_name}_schema_*.json"
            else:
                pattern = f"{table_name}_*.csv"
            
            # Find matching files
            import glob
            files = glob.glob(os.path.join(export_dir, pattern))
            
            if files:
                # Return the most recent file
                return max(files, key=os.path.getctime)
            
            return None
            
        except Exception as e:
            self.logger.error(f"Error finding export file for {table_name}: {str(e)}")
            return None
    
    def create_import_manifest(self) -> str:
        """
        Create import manifest file with import details.
        
        Returns:
            Path to manifest file
        """
        try:
            manifest = {
                "import_version": "1.0.0",
                "import_date": datetime.now().isoformat(),
                "target_database": self.config.target_db_config,
                "import_statistics": self.import_stats,
                "configuration": self.config.to_dict()
            }
            
            manifest_file = os.path.join(self.config.export_dir, "import_manifest.json")
            with open(manifest_file, 'w', encoding='utf-8') as jsonfile:
                json.dump(manifest, jsonfile, indent=2, default=str)
            
            self.logger.info(f"Import manifest created: {manifest_file}")
            return manifest_file
            
        except Exception as e:
            self.logger.error(f"Failed to create import manifest: {str(e)}")
            return ""
    
    def import_all_data(self) -> bool:
        """
        Import all data to Cloud SQL database.
        
        Returns:
            True if import successful, False otherwise
        """
        self.logger.info("Starting data import to Cloud SQL")
        self.import_stats["start_time"] = datetime.now().isoformat()
        
        try:
            # Import PostgreSQL data
            postgres_success = self.import_postgresql_tables()
            if not postgres_success:
                self.logger.error("PostgreSQL import failed")
                return False
            
            # Create import manifest
            manifest_file = self.create_import_manifest()
            
            self.import_stats["end_time"] = datetime.now().isoformat()
            
            # Log final statistics
            self.logger.info("Import completed successfully")
            self.logger.info(f"Total tables processed: {self.import_stats['tables_processed']}")
            self.logger.info(f"Total records imported: {self.import_stats['imported_records']}")
            self.logger.info(f"Total records failed: {self.import_stats['failed_records']}")
            self.logger.info(f"Total errors: {len(self.import_stats['errors'])}")
            
            if self.import_stats["errors"]:
                self.logger.warning("Import completed with errors:")
                for error in self.import_stats["errors"]:
                    self.logger.warning(f"  - {error}")
            
            return True
            
        except Exception as e:
            self.logger.error(f"Import failed: {str(e)}")
            self.import_stats["errors"].append(f"Import failed: {str(e)}")
            self.import_stats["end_time"] = datetime.now().isoformat()
            return False
    
    def close_connections(self):
        """Close database connections."""
        if self.cloudsql_engine:
            self.cloudsql_engine.dispose()
            self.logger.info("Cloud SQL connection closed")

def main():
    """Main function to run the import process."""
    print("Starting data import to Cloud SQL for KawKawTrack migration...")
    
    # Create importer
    importer = CloudSQLImporter()
    
    try:
        # Perform import
        success = importer.import_all_data()
        
        if success:
            print("✅ Data import completed successfully!")
            print(f"📊 Import statistics:")
            print(f"   - Tables processed: {importer.import_stats['tables_processed']}")
            print(f"   - Records imported: {importer.import_stats['imported_records']}")
            print(f"   - Records failed: {importer.import_stats['failed_records']}")
            print(f"   - Errors: {len(importer.import_stats['errors'])}")
        else:
            print("❌ Data import failed!")
            print(f"📄 Check log file for details: {importer.config.get_log_file_path('import')}")
            return 1
    
    except Exception as e:
        print(f"❌ Import process failed with error: {str(e)}")
        return 1
    
    finally:
        importer.close_connections()
    
    return 0

if __name__ == "__main__":
    sys.exit(main())