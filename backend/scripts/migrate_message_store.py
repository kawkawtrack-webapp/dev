#!/usr/bin/env python3
"""
Specific migration script for message_store table
This table exists in the database but has no SQLAlchemy model
"""

import sys
import os
import json
from datetime import datetime
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Load environment variables from the project root
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
env_path = os.path.join(project_root, '.env')
load_dotenv(env_path)

class MessageStoreMigrator:
    def __init__(self, dry_run=False):
        self.dry_run = dry_run
        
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
        
        # Create engines
        self.local_engine = create_engine(self.local_url)
        self.cloudsql_engine = create_engine(self.cloudsql_url)
        
        print("Message Store Migration Tool Initialized")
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

    def create_message_store_table(self):
        """Create message_store table in Cloud SQL"""
        if self.dry_run:
            print("[DRY RUN] Would create message_store table in Cloud SQL")
            return True
            
        print("Creating message_store table in Cloud SQL...")
        
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS message_store (
            id INTEGER PRIMARY KEY,
            session_id TEXT NOT NULL,
            message JSONB NOT NULL
        );
        """
        
        try:
            with self.cloudsql_engine.connect() as conn:
                conn.execute(text(create_table_sql))
                conn.commit()
                print("Successfully created message_store table in Cloud SQL")
                return True
        except Exception as e:
            print(f"Failed to create message_store table: {e}")
            return False

    def migrate_message_store_data(self):
        """Migrate data from local message_store to Cloud SQL"""
        print("\nMigrating message_store table...")
        print("=" * 50)
        
        start_time = datetime.now()
        
        try:
            # Export data from local
            with self.local_engine.connect() as conn:
                result = conn.execute(text("SELECT * FROM message_store"))
                columns = result.keys()
                rows = result.fetchall()
                
                # Convert to list of dictionaries
                data = []
                for row in rows:
                    row_dict = dict(zip(columns, row))
                    # Handle JSON serialization
                    for key, value in row_dict.items():
                        if hasattr(value, 'isoformat'):
                            row_dict[key] = value.isoformat()
                        elif isinstance(value, dict):
                            # Convert dict to JSON string for PostgreSQL JSONB
                            import json
                            row_dict[key] = json.dumps(value)
                    data.append(row_dict)
                
                print(f"Exported {len(data)} rows from message_store")
            
            if not self.dry_run and data:
                # Import data to Cloud SQL
                with self.cloudsql_engine.connect() as conn:
                    # Use INSERT ... ON CONFLICT DO NOTHING to handle duplicates
                    insert_sql = text("""
                        INSERT INTO message_store (id, session_id, message) 
                        VALUES (:id, :session_id, :message) 
                        ON CONFLICT (id) DO NOTHING
                    """)
                    
                    # Insert data in batches
                    batch_size = 1000
                    imported_count = 0
                    for i in range(0, len(data), batch_size):
                        batch = data[i:i + batch_size]
                        
                        try:
                            result = conn.execute(insert_sql, batch)
                            imported_count += result.rowcount
                            
                            if i % (batch_size * 5) == 0:
                                print(f"Imported {imported_count}/{len(data)} rows...")
                        except Exception as batch_error:
                            print(f"Warning: Batch import failed: {batch_error}")
                            # Try individual rows
                            for row in batch:
                                try:
                                    conn.execute(insert_sql, [row])
                                    imported_count += 1
                                except Exception as row_error:
                                    print(f"Skipping row due to error: {row_error}")
                    
                    conn.commit()
                    print(f"Successfully imported {imported_count}/{len(data)} rows to message_store")
            elif self.dry_run:
                print(f"[DRY RUN] Would migrate {len(data)} rows for message_store")
            
            # Record migration stats
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            success = True
            print(f"Migration completed in {duration:.2f} seconds")
            
            return success, len(data), imported_count if not self.dry_run else 0
            
        except Exception as e:
            error_msg = f"Failed to migrate message_store: {str(e)}"
            print(f"ERROR: {error_msg}")
            return False, 0, 0

    def verify_migration(self):
        """Verify migration by comparing row counts"""
        if self.dry_run:
            print("[DRY RUN] Skipping verification")
            return True
            
        print("\nVerifying message_store migration...")
        print("=" * 50)
        
        try:
            # Get local row count
            with self.local_engine.connect() as conn:
                local_count = conn.execute(text("SELECT COUNT(*) FROM message_store")).scalar()
            
            # Get Cloud SQL row count
            with self.cloudsql_engine.connect() as conn:
                cloudsql_count = conn.execute(text("SELECT COUNT(*) FROM message_store")).scalar()
            
            match = local_count == cloudsql_count
            status = "OK" if match else "FAIL"
            print(f"{status} message_store: Local={local_count}, Cloud SQL={cloudsql_count}")
            
            return match
            
        except Exception as e:
            print(f"Verification failed: {e}")
            return False

    def run_migration(self):
        """Run complete message_store migration"""
        print("Starting Message Store Migration")
        print("=" * 50)
        
        # Test connections
        if not self.test_connections():
            return False
        
        # Create table
        if not self.create_message_store_table():
            return False
        
        # Migrate data
        success, exported_count, imported_count = self.migrate_message_store_data()
        
        # Verify migration
        verification_success = self.verify_migration()
        
        # Generate report
        report = {
            "start_time": datetime.now().isoformat(),
            "table_name": "message_store",
            "rows_exported": exported_count,
            "rows_imported": imported_count,
            "success": success and verification_success,
            "verification_success": verification_success
        }
        
        # Save report
        report_filename = f"message_store_migration_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_filename, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        print(f"\nMigration report saved to: {report_filename}")
        
        if success and verification_success:
            print("\n[SUCCESS] Message store migration completed successfully!")
        else:
            print("\n[FAILED] Message store migration completed with issues!")
        
        return success and verification_success

def main():
    import argparse
    parser = argparse.ArgumentParser(description='Migrate message_store table from local PostgreSQL to Cloud SQL')
    parser.add_argument('--dry-run', action='store_true', 
                       help='Run migration without making actual changes')
    
    args = parser.parse_args()
    
    # Create migrator and run migration
    migrator = MessageStoreMigrator(dry_run=args.dry_run)
    success = migrator.run_migration()
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()