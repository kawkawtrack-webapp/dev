#!/usr/bin/env python3
"""
Database Migration Script: Local PostgreSQL to Cloud SQL via Proxy

This script performs a complete migration from local PostgreSQL to Cloud SQL
using the Cloud SQL Proxy connection. It handles:
- Data export from local PostgreSQL
- Schema creation in Cloud SQL
- Data import with relationship preservation
- Progress tracking and error handling
- Migration report generation

Usage:
    python migrate_to_cloudsql.py [--dry-run] [--tables=table1,table2]
"""

import sys
import os
import argparse
import json
from datetime import datetime
from sqlalchemy import create_engine, text, inspect
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import psycopg2
from psycopg2.extras import RealDictCursor

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import Base
from config import get_database_config

# Load environment variables
load_dotenv()

class DatabaseMigrator:
    def __init__(self, dry_run=False, specific_tables=None):
        self.dry_run = dry_run
        self.specific_tables = specific_tables or []
        self.migration_report = {
            "start_time": datetime.now().isoformat(),
            "source_db": "local_postgresql",
            "target_db": "cloudsql_via_proxy",
            "tables_migrated": {},
            "errors": [],
            "warnings": [],
            "summary": {}
        }
        
        # Initialize database connections
        self.local_config = self._get_local_db_config()
        self.cloudsql_config = self._get_cloudsql_db_config()
        
        # Create engines
        self.local_engine = create_engine(self.local_config["url"])
        self.cloudsql_engine = create_engine(self.cloudsql_config["url"])
        
        # Create sessions
        self.LocalSession = sessionmaker(bind=self.local_engine)
        self.CloudSQLSession = sessionmaker(bind=self.cloudsql_engine)
        
        print("Database Migration Tool Initialized")
        print(f"Dry Run: {self.dry_run}")
        if self.specific_tables:
            print(f"Specific Tables: {', '.join(self.specific_tables)}")
        print()

    def _get_local_db_config(self):
        """Get local PostgreSQL configuration"""
        return {
            "url": os.getenv(
                "DATABASE_URL", 
                "postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app"
            )
        }
    
    def _get_cloudsql_db_config(self):
        """Get Cloud SQL configuration via proxy"""
        return {
            "url": f"postgresql://{os.getenv('CLOUD_SQL_DB_USER', 'kkt_user')}:{os.getenv('CLOUD_SQL_DB_PASSWORD')}@{os.getenv('CLOUD_SQL_PROXY_HOST', 'localhost')}:{os.getenv('CLOUD_SQL_PROXY_PORT', '5433')}/{os.getenv('CLOUD_SQL_DB_NAME', 'kktweb_app')}"
        }

    def test_connections(self):
        """Test both database connections"""
        print("Testing database connections...")
        
        # Test local connection
        try:
            with self.local_engine.connect() as conn:
                result = conn.execute(text("SELECT version()")).fetchone()
                print(f"Local PostgreSQL: {result[0][:50]}...")
        except Exception as e:
            print(f"Local PostgreSQL connection failed: {e}")
            return False
        
        # Test Cloud SQL connection
        try:
            with self.cloudsql_engine.connect() as conn:
                result = conn.execute(text("SELECT version()")).fetchone()
                print(f"Cloud SQL via Proxy: {result[0][:50]}...")
        except Exception as e:
            print(f"Cloud SQL connection failed: {e}")
            return False
        
        print("Both connections successful!")
        return True

    def get_table_list(self):
        """Get list of all tables to migrate"""
        inspector = inspect(self.local_engine)
        tables = inspector.get_table_names()
        
        # Filter tables if specific tables requested
        if self.specific_tables:
            tables = [t for t in tables if t in self.specific_tables]
        
        # Order tables to handle foreign key dependencies
        # Tables without dependencies first
        dependency_order = [
            'users', 'badges', 'food_items',
            'user_preferences', 'nutrition_goals',
            'meals', 'meal_images', 'nutrition_data',
            'user_health_metrics', 'mood_tracking',
            'water_intake', 'exercise_logs', 'sleep_tracking',
            'daily_nutrition_summaries', 'user_badges'
        ]
        
        ordered_tables = []
        for table in dependency_order:
            if table in tables:
                ordered_tables.append(table)
        
        # Add any remaining tables
        for table in tables:
            if table not in ordered_tables:
                ordered_tables.append(table)
        
        return ordered_tables

    def export_table_data(self, table_name):
        """Export all data from a table"""
        print(f"Exporting data from {table_name}...")
        
        try:
            with self.local_engine.connect() as conn:
                # Get row count
                count_result = conn.execute(text(f"SELECT COUNT(*) FROM {table_name}"))
                row_count = count_result.scalar()
                
                if row_count == 0:
                    print(f"   Table {table_name} is empty")
                    return []
                
                # Export all data
                result = conn.execute(text(f"SELECT * FROM {table_name}"))
                columns = result.keys()
                rows = result.fetchall()
                
                # Convert to list of dictionaries
                data = []
                for row in rows:
                    row_dict = dict(zip(columns, row))
                    # Handle datetime serialization
                    for key, value in row_dict.items():
                        if hasattr(value, 'isoformat'):
                            row_dict[key] = value.isoformat()
                    data.append(row_dict)
                
                print(f"   Exported {len(data)} rows from {table_name}")
                return data
                
        except Exception as e:
            error_msg = f"Failed to export {table_name}: {str(e)}"
            print(f"   {error_msg}")
            self.migration_report["errors"].append(error_msg)
            return None

    def create_table_schema(self, table_name):
        """Create table schema in Cloud SQL"""
        if self.dry_run:
            print(f"   [DRY RUN] Would create schema for {table_name}")
            return True
        
        print(f"   Creating schema for {table_name}...")
        
        try:
            # Create table using SQLAlchemy models
            Base.metadata.create_all(bind=self.cloudsql_engine, tables=[Base.metadata.tables[table_name]])
            print(f"   Schema created for {table_name}")
            return True
            
        except Exception as e:
            error_msg = f"Failed to create schema for {table_name}: {str(e)}"
            print(f"   {error_msg}")
            self.migration_report["errors"].append(error_msg)
            return False

    def import_table_data(self, table_name, data):
        """Import data into Cloud SQL table"""
        if not data:
            return True
            
        if self.dry_run:
            print(f"   [DRY RUN] Would import {len(data)} rows to {table_name}")
            return True
        
        print(f"   Importing {len(data)} rows to {table_name}...")
        
        try:
            with self.cloudsql_engine.connect() as conn:
                # Get table columns
                inspector = inspect(self.cloudsql_engine)
                columns = [col['name'] for col in inspector.get_columns(table_name)]
                
                # Prepare insert statement
                placeholders = ', '.join([f':{col}' for col in columns])
                insert_sql = text(f"INSERT INTO {table_name} ({', '.join(columns)}) VALUES ({placeholders})")
                
                # Insert data in batches
                batch_size = 1000
                imported_count = 0
                
                for i in range(0, len(data), batch_size):
                    batch = data[i:i + batch_size]
                    
                    # Filter batch data to only include valid columns
                    filtered_batch = []
                    for row in batch:
                        filtered_row = {col: row.get(col) for col in columns}
                        filtered_batch.append(filtered_row)
                    
                    conn.execute(insert_sql, filtered_batch)
                    imported_count += len(filtered_batch)
                    
                    if i % (batch_size * 5) == 0:  # Progress update every 5 batches
                        print(f"      Imported {imported_count}/{len(data)} rows...")
                
                conn.commit()
                print(f"   Successfully imported {imported_count} rows to {table_name}")
                return True
                
        except Exception as e:
            error_msg = f"Failed to import data to {table_name}: {str(e)}"
            print(f"   {error_msg}")
            self.migration_report["errors"].append(error_msg)
            return False

    def migrate_table(self, table_name):
        """Migrate a single table"""
        print(f"\nMigrating table: {table_name}")
        print("=" * 50)
        
        start_time = datetime.now()
        
        # Export data
        data = self.export_table_data(table_name)
        if data is None:
            return False
        
        # Create schema
        if not self.create_table_schema(table_name):
            return False
        
        # Import data
        success = self.import_table_data(table_name, data)
        
        # Record migration stats
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        self.migration_report["tables_migrated"][table_name] = {
            "rows_exported": len(data) if data else 0,
            "rows_imported": len(data) if data and success else 0,
            "duration_seconds": duration,
            "success": success
        }
        
        return success

    def verify_migration(self):
        """Verify migration by comparing row counts"""
        print("\nVerifying migration...")
        print("=" * 50)
        
        verification_results = {}
        
        for table_name in self.migration_report["tables_migrated"]:
            try:
                # Get local row count
                with self.local_engine.connect() as conn:
                    local_count = conn.execute(text(f"SELECT COUNT(*) FROM {table_name}")).scalar()
                
                # Get Cloud SQL row count
                with self.cloudsql_engine.connect() as conn:
                    cloudsql_count = conn.execute(text(f"SELECT COUNT(*) FROM {table_name}")).scalar()
                
                verification_results[table_name] = {
                    "local_count": local_count,
                    "cloudsql_count": cloudsql_count,
                    "match": local_count == cloudsql_count
                }
                
                status = "OK" if local_count == cloudsql_count else "FAIL"
                print(f"{status} {table_name}: Local={local_count}, Cloud SQL={cloudsql_count}")
                
            except Exception as e:
                verification_results[table_name] = {
                    "error": str(e),
                    "match": False
                }
                print(f"FAIL {table_name}: Verification failed - {str(e)}")
        
        self.migration_report["verification"] = verification_results
        return all(result.get("match", False) for result in verification_results.values())

    def generate_report(self):
        """Generate migration report"""
        print("\nMigration Report")
        print("=" * 50)
        
        # Calculate summary
        total_tables = len(self.migration_report["tables_migrated"])
        successful_tables = sum(1 for t in self.migration_report["tables_migrated"].values() if t["success"])
        total_rows_exported = sum(t["rows_exported"] for t in self.migration_report["tables_migrated"].values())
        total_rows_imported = sum(t["rows_imported"] for t in self.migration_report["tables_migrated"].values())
        
        self.migration_report["summary"] = {
            "total_tables": total_tables,
            "successful_tables": successful_tables,
            "failed_tables": total_tables - successful_tables,
            "total_rows_exported": total_rows_exported,
            "total_rows_imported": total_rows_imported,
            "success_rate": (successful_tables / total_tables * 100) if total_tables > 0 else 0
        }
        
        # Print summary
        print(f"📈 Tables Migrated: {successful_tables}/{total_tables} ({self.migration_report['summary']['success_rate']:.1f}%)")
        print(f"📤 Rows Exported: {total_rows_exported:,}")
        print(f"📥 Rows Imported: {total_rows_imported:,}")
        print(f"⚠️  Errors: {len(self.migration_report['errors'])}")
        print(f"⚠️  Warnings: {len(self.migration_report['warnings'])}")
        
        # Print errors if any
        if self.migration_report["errors"]:
            print("\n❌ Errors:")
            for error in self.migration_report["errors"]:
                print(f"   • {error}")
        
        # Save report to file
        report_filename = f"migration_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_filename, 'w') as f:
            json.dump(self.migration_report, f, indent=2, default=str)
        
        print(f"\n📄 Detailed report saved to: {report_filename}")
        
        return self.migration_report["summary"]["success_rate"] == 100.0

    def run_migration(self):
        """Run the complete migration"""
        print("🚀 Starting Database Migration")
        print("=" * 50)
        
        # Test connections
        if not self.test_connections():
            return False
        
        # Get tables to migrate
        tables = self.get_table_list()
        print(f"\n📋 Tables to migrate: {', '.join(tables)}")
        
        if self.dry_run:
            print("\n⚠️  DRY RUN MODE - No actual changes will be made")
        
        # Migrate each table
        success_count = 0
        for table_name in tables:
            if self.migrate_table(table_name):
                success_count += 1
        
        # Verify migration
        if not self.dry_run:
            verification_success = self.verify_migration()
        else:
            verification_success = True
            print("\n⚠️  [DRY RUN] Skipping verification")
        
        # Generate report
        migration_success = self.generate_report()
        
        # Final status
        self.migration_report["end_time"] = datetime.now().isoformat()
        self.migration_report["overall_success"] = migration_success and verification_success
        
        if self.migration_report["overall_success"]:
            print("\n🎉 Migration completed successfully!")
        else:
            print("\n❌ Migration completed with issues!")
        
        return self.migration_report["overall_success"]


def main():
    parser = argparse.ArgumentParser(description='Migrate database from local PostgreSQL to Cloud SQL')
    parser.add_argument('--dry-run', action='store_true', 
                       help='Run migration without making actual changes')
    parser.add_argument('--tables', type=str,
                       help='Comma-separated list of specific tables to migrate')
    
    args = parser.parse_args()
    
    # Parse specific tables
    specific_tables = []
    if args.tables:
        specific_tables = [t.strip() for t in args.tables.split(',')]
    
    # Create migrator and run migration
    migrator = DatabaseMigrator(dry_run=args.dry_run, specific_tables=specific_tables)
    success = migrator.run_migration()
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()