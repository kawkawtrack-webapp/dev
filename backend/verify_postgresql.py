#!/usr/bin/env python3
"""
Script to verify PostgreSQL database connection and schema
"""

import sys
sys.path.append('.')

from database import get_db
from sqlalchemy import text
from config import DATABASE_URL

def main():
    print('🔍 PostgreSQL Database Schema Information:')
    print(f'Database: {DATABASE_URL}')
    print('\n' + '='*60)

    try:
        db = next(get_db())
        
        # Get PostgreSQL version
        result = db.execute(text('SELECT version();'))
        version = result.scalar()
        print(f'PostgreSQL Version: {version}')
        
        # List all tables
        result = db.execute(text("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            ORDER BY table_name;
        """))
        tables = result.fetchall()
        
        print(f'\n📋 Tables in kawkawtrack database ({len(tables)} total):')
        for i, (table_name,) in enumerate(tables, 1):
            print(f'  {i}. {table_name}')
        
        # Get current database name
        result = db.execute(text('SELECT current_database();'))
        current_db = result.scalar()
        print(f'\n🗄️  Current Database: {current_db}')
        
        # Get user count from users table directly
        result = db.execute(text('SELECT COUNT(*) FROM users;'))
        user_count = result.scalar()
        print(f'👥 Total users in users table: {user_count}')
        
        # Get all usernames directly from SQL
        result = db.execute(text('SELECT username, email FROM users ORDER BY username;'))
        users = result.fetchall()
        
        print(f'\n📝 All usernames from SQL query:')
        for i, (username, email) in enumerate(users, 1):
            print(f'  {i}. {username} ({email})')
        
        db.close()
        print('\n✅ PostgreSQL connection verified successfully!')
        
    except Exception as e:
        print(f'❌ Error: {e}')
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()