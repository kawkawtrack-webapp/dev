# PostgreSQL Integration Guide

## 🚀 Quick Start

### 1. Install Docker Desktop (One-time setup)
- Download from: https://docs.docker.com/desktop/setup/install/windows-install/
- Run installer as administrator
- Restart computer
- Start Docker Desktop

### 2. Setup PostgreSQL (One-time setup)
```bash
# Run the automated setup script
./setup-postgresql.bat
```

### 3. Start Development
```bash
# Start PostgreSQL services
./start-postgres.bat

# Start backend (in new terminal)
cd backend
python run_server.py

# Start frontend (in new terminal)
npm run dev
```

## 🗄️ Database Configuration

### Connection Details
- **Host:** localhost
- **Port:** 5432
- **Database:** kktweb_app
- **Username:** kkt_user
- **Password:** kkt_password123

### Environment Configuration
The application automatically uses PostgreSQL when available. Configuration is in `backend/.env`:

```env
# PostgreSQL Configuration (Docker)
DATABASE_URL=postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app

# SQLite Configuration (Backup/Development)
# DATABASE_URL=sqlite:///./kawkaw_track.db
```

## 🐳 Docker Management

### Start Services
```bash
docker compose up -d postgres pgadmin redis
```

### Stop Services
```bash
docker compose down
```

### View Logs
```bash
docker compose logs -f postgres
```

### Restart Services
```bash
docker compose restart postgres
```

### Check Service Status
```bash
docker compose ps
```

## 🌐 pgAdmin Web Interface

Access the database management interface:
- **URL:** http://localhost:5050
- **Email:** admin@kkt.com
- **Password:** admin123

### Adding Server in pgAdmin
1. Open http://localhost:5050
2. Login with credentials above
3. Right-click "Servers" → "Register" → "Server"
4. **General Tab:**
   - Name: KKT Database
5. **Connection Tab:**
   - Host: postgres (or localhost)
   - Port: 5432
   - Database: kktweb_app
   - Username: kkt_user
   - Password: kkt_password123

## 🔧 Database Management

### Initialize Database
```bash
cd backend
python scripts/init_postgres_db.py
```

### Create Test User
```bash
cd backend
python scripts/create_test_user.py
```

### Database Migrations
```bash
cd backend
python scripts/migrate_db.py
```

## 🔄 Switching Between SQLite and PostgreSQL

### Use PostgreSQL (Default)
In `backend/.env`:
```env
DATABASE_URL=postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app
```

### Use SQLite (Fallback)
In `backend/.env`:
```env
DATABASE_URL=sqlite:///./kawkaw_track.db
```

## 🚨 Troubleshooting

### PostgreSQL Won't Start
1. Ensure Docker Desktop is running
2. Check if port 5432 is available:
   ```bash
   netstat -an | findstr :5432
   ```
3. Restart Docker services:
   ```bash
   docker compose down
   docker compose up -d postgres
   ```

### Connection Refused
1. Wait for PostgreSQL to fully start (can take 30-60 seconds)
2. Check container status:
   ```bash
   docker compose ps
   docker compose logs postgres
   ```

### Permission Denied
1. Ensure Docker Desktop is running as administrator
2. Check Windows firewall settings
3. Restart Docker Desktop

### Database Not Found
1. Run the initialization script:
   ```bash
   cd backend
   python scripts/init_postgres_db.py
   ```

## 📊 Performance Tips

### For Development
- Use the default configuration
- Enable query logging: Set `DB_ECHO=True` in `.env`

### For Production
- Use connection pooling
- Set `DB_ECHO=False`
- Configure proper backup strategy

## 🔐 Security Notes

### Development Environment
- Default passwords are for development only
- Change passwords for production use
- Use environment variables for sensitive data

### Production Environment
- Use strong passwords
- Enable SSL connections
- Restrict network access
- Regular security updates

## 📝 Additional Resources

- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [FastAPI Database Documentation](https://fastapi.tiangolo.com/tutorial/sql-databases/)