"""
Export Local Data Script for KawKawTrack Migration

This script exports data from the local PostgreSQL database for migration to Cloud SQL.
It supports batch processing, data validation, and detailed logging.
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
from sqlalchemy.exc import SQLAlchemyError, OperationalError
from sqlalchemy.orm import sessionmaker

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

class LocalDataExporter:
    """Exporter for local PostgreSQL and SQLite databases."""
    
    def __init__(self, config=None):
        """
        Initialize the data exporter.
        
        Args:
            config: Migration configuration (optional)
        """
        self.config = config or migration_config
        self.postgres_engine = None
        self.sqlite_engine = None
        self.logger = self._setup_logger()
        self.export_stats = {
            "total_records": 0,
            "exported_records": 0,
            "failed_records": 0,
            "tables_processed": 0,
            "start_time": None,
            "end_time": None,
            "errors": []
        }
    
    def _setup_logger(self) -> logging.Logger:
        """Set up logging for the export process."""
        logger = logging.getLogger("local_data_exporter")
        logger.setLevel(logging.INFO)
        
        # Create log file
        log_file = self.config.get_log_file_path("export")
        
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
    
    def connect_postgresql(self) -> bool:
        """
        Connect to local PostgreSQL database.
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            db_config = self.config.source_db_config
            self.postgres_engine = create_engine(
                db_config["url"],
                **db_config["pool_config"],
                connect_args=db_config["connection_args"]
            )
            
            # Test connection
            with self.postgres_engine.connect() as conn:
                result = conn.execute(text("SELECT 1"))
                result.fetchone()
            
            self.logger.info("Successfully connected to local PostgreSQL database")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to connect to PostgreSQL: {str(e)}")
            self.export_stats["errors"].append(f"PostgreSQL connection failed: {str(e)}")
            return False
    
    def connect_sqlite(self) -> bool:
        """
        Connect to local SQLite database (emotion monitoring).
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            # SQLite database path
            sqlite_path = os.getenv("DB_CONNECTION_STRING", "../instance/kawkawtrack.db")
            sqlite_url = f"sqlite:///{sqlite_path}"
            
            self.sqlite_engine = create_engine(sqlite_url)
            
            # Test connection
            with self.sqlite_engine.connect() as conn:
                result = conn.execute(text("SELECT 1"))
                result.fetchone()
            
            self.logger.info(f"Successfully connected to SQLite database: {sqlite_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to connect to SQLite: {str(e)}")
            self.export_stats["errors"].append(f"SQLite connection failed: {str(e)}")
            return False
    
    def get_table_schema(self, engine, table_name: str) -> Dict[str, Any]:
        """
        Get table schema information.
        
        Args:
            engine: SQLAlchemy engine
            table_name: Name of the table
            
        Returns:
            Dictionary with schema information
        """
        try:
            inspector = inspect(engine)
            columns = inspector.get_columns(table_name)
            foreign_keys = inspector.get_foreign_keys(table_name)
            primary_keys = inspector.get_pk_constraint(table_name)
            
            schema_info = {
                "table_name": table_name,
                "columns": columns,
                "foreign_keys": foreign_keys,
                "primary_keys": primary_keys,
                "column_count": len(columns)
            }
            
            return schema_info
            
        except Exception as e:
            self.logger.error(f"Failed to get schema for table {table_name}: {str(e)}")
            return {}
    
    def export_table_to_csv(self, engine, table_name: str, batch_size: Optional[int] = None) -> Tuple[bool, str]:
        """
        Export table data to CSV file.
        
        Args:
            engine: SQLAlchemy engine
            table_name: Name of the table
            batch_size: Number of records per batch
            
        Returns:
            Tuple of (success, export_file_path)
        """
        try:
            batch_size = batch_size or self.config.batch_size
            export_file = self.config.get_export_file_path(table_name)
            
            # Get table schema
            schema = self.get_table_schema(engine, table_name)
            if not schema:
                return False, ""
            
            # Get column names
            column_names = [col["name"] for col in schema["columns"]]
            
            # Count total records
            with engine.connect() as conn:
                count_result = conn.execute(text(f"SELECT COUNT(*) FROM {table_name}"))
                total_records = count_result.scalar()
            
            if total_records == 0:
                self.logger.warning(f"Table {table_name} is empty")
                return True, export_file
            
            self.logger.info(f"Exporting {total_records} records from {table_name}")
            
            # Export data in batches
            exported_count = 0
            with open(export_file, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=column_names)
                writer.writeheader()
                
                with engine.connect() as conn:
                    offset = 0
                    while offset < total_records:
                        query = text(f"""
                            SELECT * FROM {table_name} 
                            ORDER BY {schema['primary_keys']['constrained_columns'][0] if schema['primary_keys']['constrained_columns'] else '1'}
                            LIMIT :limit OFFSET :offset
                        """)
                        
                        result = conn.execute(query, {"limit": batch_size, "offset": offset})
                        batch_data = result.fetchall()
                        
                        # Write batch to CSV
                        for row in batch_data:
                            row_dict = dict(zip(column_names, row))
                            # Handle special data types
                            for col_name, value in row_dict.items():
                                if value is None:
                                    row_dict[col_name] = ""
                                elif isinstance(value, (dict, list)):
                                    row_dict[col_name] = json.dumps(value)
                            
                            writer.writerow(row_dict)
                            exported_count += 1
                        
                        offset += batch_size
                        self.logger.info(f"Exported {exported_count}/{total_records} records from {table_name}")
                        
                        # Add delay to prevent overwhelming the database
                        time.sleep(0.1)
            
            self.logger.info(f"Successfully exported {exported_count} records from {table_name} to {export_file}")
            self.export_stats["exported_records"] += exported_count
            self.export_stats["total_records"] += total_records
            
            return True, export_file
            
        except Exception as e:
            self.logger.error(f"Failed to export table {table_name}: {str(e)}")
            self.export_stats["errors"].append(f"Table {table_name} export failed: {str(e)}")
            return False, ""
    
    def export_table_schema(self, engine, table_name: str) -> Tuple[bool, str]:
        """
        Export table schema to JSON file.
        
        Args:
            engine: SQLAlchemy engine
            table_name: Name of the table
            
        Returns:
            Tuple of (success, schema_file_path)
        """
        try:
            schema = self.get_table_schema(engine, table_name)
            if not schema:
                return False, ""
            
            schema_file = self.config.get_export_file_path(f"{table_name}_schema")
            schema_file = schema_file.replace('.csv', '.json')
            
            with open(schema_file, 'w', encoding='utf-8') as jsonfile:
                json.dump(schema, jsonfile, indent=2, default=str)
            
            self.logger.info(f"Successfully exported schema for {table_name} to {schema_file}")
            return True, schema_file
            
        except Exception as e:
            self.logger.error(f"Failed to export schema for table {table_name}: {str(e)}")
            return False, ""
    
    def export_postgresql_tables(self) -> bool:
        """
        Export all PostgreSQL tables.
        
        Returns:
            True if export successful, False otherwise
        """
        if not self.postgres_engine:
            if not self.connect_postgresql():
                return False
        
        try:
            tables_to_export = self.config.get_table_migration_order()
            exported_tables = []
            
            for table_name in tables_to_export:
                self.logger.info(f"Starting export for PostgreSQL table: {table_name}")
                
                # Check if table exists
                inspector = inspect(self.postgres_engine)
                if table_name not in inspector.get_table_names():
                    self.logger.warning(f"Table {table_name} not found in PostgreSQL database")
                    continue
                
                # Export schema
                schema_success, schema_file = self.export_table_schema(self.postgres_engine, table_name)
                if not schema_success:
                    self.logger.error(f"Failed to export schema for {table_name}")
                    continue
                
                # Export data
                data_success, data_file = self.export_table_to_csv(self.postgres_engine, table_name)
                if not data_success:
                    self.logger.error(f"Failed to export data for {table_name}")
                    continue
                
                exported_tables.append({
                    "table_name": table_name,
                    "schema_file": schema_file,
                    "data_file": data_file,
                    "status": MigrationStatus.COMPLETED
                })
                
                self.export_stats["tables_processed"] += 1
            
            self.logger.info(f"PostgreSQL export completed. Exported {len(exported_tables)} tables")
            return len(exported_tables) > 0
            
        except Exception as e:
            self.logger.error(f"PostgreSQL export failed: {str(e)}")
            self.export_stats["errors"].append(f"PostgreSQL export failed: {str(e)}")
            return False
    
    def export_sqlite_tables(self) -> bool:
        """
        Export all SQLite tables (emotion monitoring).
        
        Returns:
            True if export successful, False otherwise
        """
        if not self.connect_sqlite():
            self.logger.warning("SQLite connection failed, skipping emotion monitoring data")
            return True  # Not critical for main migration
        
        try:
            tables_to_export = self.config.get_sqlite_table_migration_order()
            exported_tables = []
            
            for table_name in tables_to_export:
                self.logger.info(f"Starting export for SQLite table: {table_name}")
                
                # Check if table exists
                inspector = inspect(self.sqlite_engine)
                if table_name not in inspector.get_table_names():
                    self.logger.warning(f"Table {table_name} not found in SQLite database")
                    continue
                
                # Export schema
                schema_success, schema_file = self.export_table_schema(self.sqlite_engine, table_name)
                if not schema_success:
                    self.logger.error(f"Failed to export schema for {table_name}")
                    continue
                
                # Export data
                data_success, data_file = self.export_table_to_csv(self.sqlite_engine, table_name)
                if not data_success:
                    self.logger.error(f"Failed to export data for {table_name}")
                    continue
                
                exported_tables.append({
                    "table_name": table_name,
                    "schema_file": schema_file,
                    "data_file": data_file,
                    "status": MigrationStatus.COMPLETED
                })
                
                self.export_stats["tables_processed"] += 1
            
            self.logger.info(f"SQLite export completed. Exported {len(exported_tables)} tables")
            return True
            
        except Exception as e:
            self.logger.error(f"SQLite export failed: {str(e)}")
            self.export_stats["errors"].append(f"SQLite export failed: {str(e)}")
            return False
    
    def create_export_manifest(self) -> str:
        """
        Create export manifest file with export details.
        
        Returns:
            Path to manifest file
        """
        try:
            manifest = {
                "export_version": "1.0.0",
                "export_date": datetime.now().isoformat(),
                "source_database": self.config.source_db_config,
                "export_statistics": self.export_stats,
                "configuration": self.config.to_dict()
            }
            
            manifest_file = os.path.join(self.config.export_dir, "export_manifest.json")
            with open(manifest_file, 'w', encoding='utf-8') as jsonfile:
                json.dump(manifest, jsonfile, indent=2, default=str)
            
            self.logger.info(f"Export manifest created: {manifest_file}")
            return manifest_file
            
        except Exception as e:
            self.logger.error(f"Failed to create export manifest: {str(e)}")
            return ""
    
    def export_all_data(self) -> bool:
        """
        Export all data from local databases.
        
        Returns:
            True if export successful, False otherwise
        """
        self.logger.info("Starting data export from local databases")
        self.export_stats["start_time"] = datetime.now().isoformat()
        
        try:
            # Export PostgreSQL data
            postgres_success = self.export_postgresql_tables()
            if not postgres_success:
                self.logger.error("PostgreSQL export failed")
                return False
            
            # Export SQLite data (emotion monitoring)
            sqlite_success = self.export_sqlite_tables()
            if not sqlite_success:
                self.logger.warning("SQLite export failed, but continuing")
            
            # Create export manifest
            manifest_file = self.create_export_manifest()
            
            self.export_stats["end_time"] = datetime.now().isoformat()
            
            # Log final statistics
            self.logger.info("Export completed successfully")
            self.logger.info(f"Total tables processed: {self.export_stats['tables_processed']}")
            self.logger.info(f"Total records exported: {self.export_stats['exported_records']}")
            self.logger.info(f"Total errors: {len(self.export_stats['errors'])}")
            
            if self.export_stats["errors"]:
                self.logger.warning("Export completed with errors:")
                for error in self.export_stats["errors"]:
                    self.logger.warning(f"  - {error}")
            
            return True
            
        except Exception as e:
            self.logger.error(f"Export failed: {str(e)}")
            self.export_stats["errors"].append(f"Export failed: {str(e)}")
            self.export_stats["end_time"] = datetime.now().isoformat()
            return False
    
    def close_connections(self):
        """Close database connections."""
        if self.postgres_engine:
            self.postgres_engine.dispose()
            self.logger.info("PostgreSQL connection closed")
        
        if self.sqlite_engine:
            self.sqlite_engine.dispose()
            self.logger.info("SQLite connection closed")

def main():
    """Main function to run the export process."""
    print("Starting local data export for KawKawTrack migration...")
    
    # Create exporter
    exporter = LocalDataExporter()
    
    try:
        # Perform export
        success = exporter.export_all_data()
        
        if success:
            print("✅ Data export completed successfully!")
            print(f"📁 Export files saved to: {exporter.config.export_dir}")
            print(f"📊 Export statistics:")
            print(f"   - Tables processed: {exporter.export_stats['tables_processed']}")
            print(f"   - Records exported: {exporter.export_stats['exported_records']}")
            print(f"   - Errors: {len(exporter.export_stats['errors'])}")
        else:
            print("❌ Data export failed!")
            print(f"📄 Check log file for details: {exporter.config.get_log_file_path('export')}")
            return 1
    
    except Exception as e:
        print(f"❌ Export process failed with error: {str(e)}")
        return 1
    
    finally:
        exporter.close_connections()
    
    return 0

if __name__ == "__main__":
    sys.exit(main())