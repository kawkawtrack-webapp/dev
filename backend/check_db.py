import sqlite3

def check_database():
    conn = sqlite3.connect('kkt_test.db')
    cursor = conn.cursor()

    print('=== DATABASE TABLES ===')
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()
    for table in tables:
        print(f'Table: {table[0]}')

    print('\n=== USERS TABLE SCHEMA ===')
    cursor.execute('PRAGMA table_info(users)')
    columns = cursor.fetchall()
    for col in columns:
        print(f'Column: {col[1]}, Type: {col[2]}, NotNull: {col[3]}, Default: {col[4]}, PK: {col[5]}')

    print('\n=== ALL USERS ===')
    cursor.execute('SELECT * FROM users')
    users = cursor.fetchall()
    for i, user in enumerate(users):
        print(f'User {i+1}: {user}')

    print('\n=== DEMO USER SEARCH ===')
    # Try different ways to find demo user
    cursor.execute("SELECT * FROM users WHERE username LIKE '%demo%' OR email LIKE '%demo%'")
    demo_users = cursor.fetchall()
    if demo_users:
        for demo in demo_users:
            print(f'Demo User Found: {demo}')
    else:
        print('No demo users found by username/email pattern')

    conn.close()

if __name__ == "__main__":
    check_database()