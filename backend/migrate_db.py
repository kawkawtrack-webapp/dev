#!/usr/bin/env python3
"""
Database Migration Script for KKT Web Application

This script will:
1. Drop all existing tables (if they exist)
2. Create all new tables based on the updated models
3. Seed the database with sample data for testing

Usage:
    python migrate_db.py [--seed]
    
Options:
    --seed    Also populate the database with sample data
"""

import sys
import argparse
from sqlalchemy import text
from db.database import engine, SessionLocal
from models import Base
import init_db
import seed_db

def drop_all_tables():
    """Drop all existing tables"""
    print("🗑️  Dropping all existing tables...")
    
    with engine.connect() as connection:
        # Get all table names (SQLite compatible)
        result = connection.execute(text("""
            SELECT name FROM sqlite_master 
            WHERE type='table' AND name NOT LIKE 'sqlite_%'
        """))
        
        tables = [row[0] for row in result]
        
        if tables:
            # Disable foreign key checks temporarily (SQLite)
            connection.execute(text("PRAGMA foreign_keys = OFF;"))
            
            # Drop all tables
            for table in tables:
                try:
                    connection.execute(text(f"DROP TABLE IF EXISTS {table}"))
                    print(f"   ✅ Dropped table: {table}")
                except Exception as e:
                    print(f"   ⚠️  Warning dropping table {table}: {e}")
            
            # Re-enable foreign key checks
            connection.execute(text("PRAGMA foreign_keys = ON;"))
            
            connection.commit()
            print(f"🗑️  Successfully dropped {len(tables)} tables")
        else:
            print("🗑️  No tables found to drop")

def create_all_tables():
    """Create all tables based on current models"""
    print("🏗️  Creating all tables...")
    
    try:
        Base.metadata.create_all(bind=engine)
        print("🏗️  Successfully created all tables")
        
        # List created tables (SQLite compatible)
        with engine.connect() as connection:
            result = connection.execute(text("""
                SELECT name FROM sqlite_master 
                WHERE type='table' AND name NOT LIKE 'sqlite_%'
                ORDER BY name
            """))
            
            tables = [row[0] for row in result]
            print(f"📋 Created tables ({len(tables)}):")
            for table in tables:
                print(f"   • {table}")
                
    except Exception as e:
        print(f"❌ Error creating tables: {e}")
        sys.exit(1)

def seed_database():
    """Populate database with sample data"""
    print("🌱 Seeding database with sample data...")
    
    try:
        # Run the seed script
        seed_db.main()
        print("🌱 Successfully seeded database")
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        sys.exit(1)

def verify_database():
    """Verify the current database state"""
    print("🔍 Verifying database state...")
    
    try:
        with engine.connect() as connection:
            # Check if tables exist (SQLite compatible)
            result = connection.execute(text("""
                SELECT name FROM sqlite_master 
                WHERE type='table' AND name NOT LIKE 'sqlite_%'
                ORDER BY name
            """))
            
            tables = [row[0] for row in result]
            
            if tables:
                print(f"📊 Found {len(tables)} tables:")
                for table in tables:
                    print(f"   ✅ {table}")
                    
                    # Get row count for each table
                    try:
                        count_result = connection.execute(text(f"SELECT COUNT(*) FROM {table}"))
                        count = count_result.scalar()
                        print(f"      📈 {count} rows")
                    except Exception as e:
                        print(f"      ⚠️  Could not count rows: {e}")
            else:
                print("❌ No tables found in database")
                
    except Exception as e:
        print(f"❌ Error verifying database: {e}")

def main():
    parser = argparse.ArgumentParser(description='Migrate KKT database')
    parser.add_argument('--seed', action='store_true', 
                       help='Seed database with sample data after migration')
    parser.add_argument('--verify-only', action='store_true',
                       help='Only verify the current database state')
    parser.add_argument('--yes', '-y', action='store_true',
                       help='Automatically confirm all prompts')
    
    args = parser.parse_args()
    
    print("🚀 KKT Database Migration Tool")
    print("=" * 50)
    
    if args.verify_only:
        verify_database()
        return
    
    # Confirm before proceeding
    if not args.yes:
        response = input("⚠️  This will DROP ALL EXISTING TABLES and recreate them. Continue? (y/N): ")
        if response.lower() != 'y':
            print("❌ Migration cancelled")
            sys.exit(0)
    else:
        print("⚠️  Auto-confirming: This will DROP ALL EXISTING TABLES and recreate them.")
    
    try:
        # Step 1: Drop all tables
        drop_all_tables()
        
        # Step 2: Create all tables
        create_all_tables()
        
        # Step 3: Seed database if requested
        if args.seed:
            seed_database()
        
        # Step 4: Verify setup
        verify_database()
        
        print("\n🎉 Database migration completed successfully!")
        print("=" * 50)
        
        if args.seed:
            print("📝 Sample data has been added to the database")
            print("🔐 Demo user credentials:")
            print("   Email: demo@example.com")
            print("   Password: demo123")
        else:
            print("💡 To add sample data, run: python migrate_db.py --seed")
            
        print("🚀 You can now start the application!")
        
    except KeyboardInterrupt:
        print("\n❌ Migration interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Migration failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()