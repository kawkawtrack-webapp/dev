# PostgreSQL Local Setup Guide

## 🚀 Installation

### Windows
1. **Download PostgreSQL**
   - Visit: https://www.postgresql.org/download/windows/
   - Download the latest version (16.x recommended)
   - Run the installer as administrator

2. **Installation Steps**
   - Choose installation directory (default: `C:\Program Files\PostgreSQL\16`)
   - Set password for `postgres` user (remember this!)
   - Port: 5432 (default)
   - Locale: Default
   - Complete installation

3. **Verify Installation**
   ```bash
   # Open Command Prompt and test
   psql --version
   ```

### macOS
```bash
# Using Homebrew
brew install postgresql@16
brew services start postgresql@16

# Or using PostgreSQL.app
# Download from: https://postgresapp.com/
```

### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

## 🔧 Database Setup

### 1. Connect to PostgreSQL
```bash
# Windows (Command Prompt)
psql -U postgres

# macOS/Linux
sudo -u postgres psql
```

### 2. Create Database and User
```sql
-- Create database
CREATE DATABASE kktweb_app;

-- Create user
CREATE USER kkt_user WITH PASSWORD 'kkt_password123';

-- Grant privileges
GRANT ALL PRIVILEGES ON DATABASE kktweb_app TO kkt_user;

-- Connect to the new database
\c kktweb_app;

-- Grant schema privileges
GRANT ALL ON SCHEMA public TO kkt_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO kkt_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO kkt_user;

-- Exit
\q
```

### 3. Test Connection
```bash
psql -h localhost -U kkt_user -d kktweb_app
```

## 🔑 Environment Configuration

Create a `.env` file in your backend directory:

```env
# Database Configuration
DATABASE_URL=postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app

# API Keys
FATSECRET_CLIENT_ID=your_client_id_here
FATSECRET_CLIENT_SECRET=your_client_secret_here

# Upload Configuration
UPLOAD_DIR=uploads
MAX_FILE_SIZE=10485760  # 10MB
```

## 📋 Database Schema

The following tables will be created automatically by our application:

### Tables Overview
- `meals` - Stores meal scan results
- `food_items` - Individual food items detected
- `nutrition_data` - Nutritional information
- `meal_images` - Image metadata
- `users` - User information (existing)

## 🛠 Troubleshooting

### Common Issues

1. **Connection Refused**
   ```bash
   # Check if PostgreSQL is running
   # Windows
   services.msc  # Look for PostgreSQL service
   
   # macOS
   brew services list | grep postgresql
   
   # Linux
   sudo systemctl status postgresql
   ```

2. **Authentication Failed**
   - Verify username/password
   - Check `pg_hba.conf` file for authentication methods
   - Restart PostgreSQL service after changes

3. **Port Already in Use**
   ```bash
   # Check what's using port 5432
   netstat -an | findstr 5432  # Windows
   lsof -i :5432              # macOS/Linux
   ```

## 🔄 Migration from SQLite

If you want to migrate existing data:

```bash
# Export from SQLite
sqlite3 kkt_test.db .dump > backup.sql

# Import to PostgreSQL (after cleaning up SQL syntax)
psql -U kkt_user -d kktweb_app -f backup.sql
```

## 📚 Useful Commands

```sql
-- List databases
\l

-- List tables
\dt

-- Describe table
\d table_name

-- Show current database
SELECT current_database();

-- Show current user
SELECT current_user;
```