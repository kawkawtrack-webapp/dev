#!/usr/bin/env python3
"""
Script to list all users in the KawKawTrack PostgreSQL database
"""

import sys
sys.path.append('.')

from database import get_db
from models import User
from sqlalchemy.orm import Session
from config import DATABASE_URL
import sqlalchemy

def main():
    print('🔍 Database Connection Information:')
    print(f'Database URL: {DATABASE_URL}')
    print(f'SQLAlchemy version: {sqlalchemy.__version__}')

    # Check if it's PostgreSQL
    if 'postgresql' in DATABASE_URL.lower():
        print('✅ Using PostgreSQL database')
    else:
        print('❌ Not using PostgreSQL!')
        db_type = DATABASE_URL.split('://')[0]
        print(f'Current database type: {db_type}')

    print('\n' + '='*50)

    # Get database session
    try:
        db = next(get_db())
        print('✅ Database connection successful')
        
        # Query all users
        users = db.query(User).all()
        
        print(f'\n📊 Total users in kawkawtrack database: {len(users)}')
        print('\n👥 All usernames in the database:')
        print('-' * 40)
        
        for i, user in enumerate(users, 1):
            first_name = user.first_name or 'N/A'
            last_name = user.last_name or 'N/A'
            print(f'{i:2d}. Username: {user.username}')
            print(f'    Email: {user.email}')
            print(f'    Full Name: {first_name} {last_name}')
            print(f'    Active: {"✅" if user.is_active else "❌"}')
            print(f'    Verified: {"✅" if user.is_verified else "❌"}')
            print(f'    Demo User: {"✅" if user.is_demo_user else "❌"}')
            print(f'    Created: {user.created_at}')
            last_login = user.last_login or 'Never'
            print(f'    Last Login: {last_login}')
            print('-' * 40)
        
        # Additional database statistics
        print(f'\n📈 Database Statistics:')
        active_users = sum(1 for user in users if user.is_active)
        verified_users = sum(1 for user in users if user.is_verified)
        demo_users = sum(1 for user in users if user.is_demo_user)
        
        print(f'  • Active users: {active_users}/{len(users)}')
        print(f'  • Verified users: {verified_users}/{len(users)}')
        print(f'  • Demo users: {demo_users}/{len(users)}')
        print(f'  • Regular users: {len(users) - demo_users}/{len(users)}')
        
        # List just the usernames for quick reference
        print(f'\n📝 Quick Username List:')
        usernames = [user.username for user in users]
        for i, username in enumerate(usernames, 1):
            print(f'  {i}. {username}')
        
        db.close()
        
    except Exception as e:
        print(f'❌ Database connection failed: {e}')
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()