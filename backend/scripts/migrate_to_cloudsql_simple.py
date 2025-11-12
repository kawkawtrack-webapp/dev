#!/usr/bin/env python3
"""
Simple Database Migration Script: Local PostgreSQL to Cloud SQL via Proxy

This script performs a complete migration from local PostgreSQL to Cloud SQL
using the Cloud SQL Proxy connection.
"""

import sys
import os
import argparse
import json
from datetime import datetime
from sqlalchemy import create_engine, text, inspect
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Load environment variables from the project root
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
env_path = os.path.join(project_root, '.env')
load_dotenv(env_path)

from models import Base

class SimpleDatabaseMigrator:
    def __init__(self, dry_run=False):
        self.dry_run = dry_run
        self.migration_report = {
            "start_time": datetime.now().isoformat(),
            "tables_migrated": {},
            "errors": [],
            "summary": {}
        }
        
        # Database configurations
        self.local_url = os.getenv(
            "DATABASE_URL",
            "postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app"
        )
        
        # Use the exact same connection logic as test_proxy_connection.py
        cloudsql_host = os.getenv('CLOUD_SQL_PROXY_HOST', 'localhost')
        cloudsql_port = os.getenv('CLOUD_SQL_PROXY_PORT', '5433')
        cloudsql_database = os.getenv('CLOUD_SQL_DB_NAME', 'kktweb_app')
        cloudsql_user = os.getenv('CLOUD_SQL_DB_USER', 'kkt_user')
        cloudsql_password = os.getenv('CLOUD_SQL_DB_PASSWORD', '')
        
        # Fallback to generic DB settings if Cloud SQL settings are not available
        if not cloudsql_password:
            cloudsql_password = os.getenv('DB_PASSWORD', '')
        
        self.cloudsql_url = (
            f"postgresql://{cloudsql_user}:{cloudsql_password}@"
            f"{cloudsql_host}:{cloudsql_port}/{cloudsql_database}"
        )
        
        print(f"Cloud SQL Connection Configuration:")
        print(f"  Host: {cloudsql_host}")
        print(f"  Port: {cloudsql_port}")
        print(f"  Database: {cloudsql_database}")
        print(f"  User: {cloudsql_user}")
        print(f"  Password: {'*' * len(cloudsql_password) if cloudsql_password else '(not set)'}")
        
        # Create engines
        self.local_engine = create_engine(self.local_url)
        self.cloudsql_engine = create_engine(self.cloudsql_url)
        
        print("Database Migration Tool Initialized")
        print(f"Dry Run: {self.dry_run}")
        print()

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
        
        # Order tables to handle foreign key dependencies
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
        
        # Add any remaining tables that have corresponding SQLAlchemy models
        # Only include tables that exist in Base.metadata to avoid migration errors
        available_tables = [table for table in tables if table in Base.metadata.tables]
        for table in available_tables:
            if table not in ordered_tables:
                ordered_tables.append(table)
        
        return ordered_tables

    def migrate_table(self, table_name):
        """Migrate a single table"""
        print(f"\nMigrating table: {table_name}")
        print("=" * 50)
        
        start_time = datetime.now()
        
        try:
            # Export data from local
            with self.local_engine.connect() as conn:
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
                
                print(f"Exported {len(data)} rows from {table_name}")
            
            if not self.dry_run:
                # Create schema in Cloud SQL
                Base.metadata.create_all(bind=self.cloudsql_engine, tables=[Base.metadata.tables[table_name]])
                
                # Import data to Cloud SQL
                with self.cloudsql_engine.connect() as conn:
                    if data:
                        # Get table columns
                        inspector = inspect(self.cloudsql_engine)
                        columns = [col['name'] for col in inspector.get_columns(table_name)]
                        
                        # Handle existing data - use INSERT ... ON CONFLICT for PostgreSQL
                        # First, check if table has primary key
                        primary_keys = [key['name'] for key in inspector.get_pk_constraint(table_name)['constrained_columns']]
                        
                        if primary_keys:
                            # Use INSERT ... ON CONFLICT DO NOTHING for tables with primary keys
                            placeholders = ', '.join([f':{col}' for col in columns])
                            insert_sql = text(f"INSERT INTO {table_name} ({', '.join(columns)}) VALUES ({placeholders}) ON CONFLICT DO NOTHING")
                        else:
                            # Regular INSERT for tables without primary keys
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
                            
                            try:
                                # Execute batch properly for SQLAlchemy
                                if filtered_batch:
                                    result = conn.execute(insert_sql, filtered_batch)
                                    imported_count += result.rowcount
                                
                                if i % (batch_size * 5) == 0:
                                    print(f"Imported {imported_count}/{len(data)} rows...")
                            except Exception as batch_error:
                                print(f"Warning: Batch import failed for {table_name}: {batch_error}")
                                # Try individual rows for problematic batches
                                for row in filtered_batch:
                                    try:
                                        conn.execute(insert_sql, [row])
                                        imported_count += 1
                                    except Exception as row_error:
                                        print(f"Skipping row due to error: {row_error}")
                        
                        conn.commit()
                        print(f"Successfully imported {imported_count}/{len(data)} rows to {table_name}")
            else:
                print(f"[DRY RUN] Would migrate {len(data)} rows for {table_name}")
            
            # Record migration stats
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            self.migration_report["tables_migrated"][table_name] = {
                "rows_exported": len(data),
                "rows_imported": len(data) if not self.dry_run else 0,
                "duration_seconds": duration,
                "success": True
            }
            
            return True
            
        except Exception as e:
            error_msg = f"Failed to migrate {table_name}: {str(e)}"
            print(f"ERROR: {error_msg}")
            self.migration_report["errors"].append(error_msg)
            
            self.migration_report["tables_migrated"][table_name] = {
                "rows_exported": 0,
                "rows_imported": 0,
                "duration_seconds": (datetime.now() - start_time).total_seconds(),
                "success": False
            }
            
            return False

    def verify_migration(self):
        """Verify migration by comparing row counts"""
        if self.dry_run:
            print("[DRY RUN] Skipping verification")
            return True
            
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
        print(f"Tables Migrated: {successful_tables}/{total_tables} ({self.migration_report['summary']['success_rate']:.1f}%)")
        print(f"Rows Exported: {total_rows_exported:,}")
        print(f"Rows Imported: {total_rows_imported:,}")
        print(f"Errors: {len(self.migration_report['errors'])}")
        
        # Print errors if any
        if self.migration_report["errors"]:
            print("\nErrors:")
            for error in self.migration_report["errors"]:
                print(f"   • {error}")
        
        # Save report to file
        report_filename = f"migration_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_filename, 'w') as f:
            json.dump(self.migration_report, f, indent=2, default=str)
        
        print(f"\nDetailed report saved to: {report_filename}")
        
        return self.migration_report["summary"]["success_rate"] == 100.0

    def run_migration(self):
        """Run complete migration"""
        print("Starting Database Migration")
        print("=" * 50)
        
        # Test connections
        if not self.test_connections():
            return False
        
        # Get tables to migrate
        tables = self.get_table_list()
        print(f"\nTables to migrate: {', '.join(tables)}")
        
        if self.dry_run:
            print("\nDRY RUN MODE - No actual changes will be made")
        
        # Migrate each table
        success_count = 0
        for table_name in tables:
            if self.migrate_table(table_name):
                success_count += 1
        
        # Verify migration
        verification_success = self.verify_migration()
        
        # Generate report
        migration_success = self.generate_report()
        
        # Final status
        self.migration_report["end_time"] = datetime.now().isoformat()
        self.migration_report["overall_success"] = migration_success and verification_success
        
        if self.migration_report["overall_success"]:
            print("\nMigration completed successfully!")
        else:
            print("\nMigration completed with issues!")
        
        return self.migration_report["overall_success"]


def main():
    parser = argparse.ArgumentParser(description='Migrate database from local PostgreSQL to Cloud SQL')
    parser.add_argument('--dry-run', action='store_true', 
                       help='Run migration without making actual changes')
    
    args = parser.parse_args()
    
    # Create migrator and run migration
    migrator = SimpleDatabaseMigrator(dry_run=args.dry_run)
    success = migrator.run_migration()
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()