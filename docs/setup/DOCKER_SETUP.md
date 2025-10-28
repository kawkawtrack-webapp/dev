# 🐳 Docker Setup Guide for KKT Web App

This guide will help you set up PostgreSQL database using Docker for the KKT Web Application.

## 📋 Prerequisites

- Docker Desktop installed and running
- Docker Compose (included with Docker Desktop)

## 🚀 Quick Start

### 1. Start the Database

```bash
# Start PostgreSQL, pgAdmin, and Redis
docker-compose up -d

# Or start only PostgreSQL
docker-compose up -d postgres
```

### 2. Verify Services

```bash
# Check running containers
docker ps

# Check logs
docker-compose logs postgres
docker-compose logs pgadmin
```

### 3. Connect to Database

**Using psql (command line):**
```bash
# Connect from host machine
psql -h localhost -U kkt_user -d kktweb_app

# Or connect from inside container
docker exec -it kkt_postgres psql -U kkt_user -d kktweb_app
```

**Using pgAdmin (web interface):**
- Open: http://localhost:5050
- Email: admin@kkt.com
- Password: admin123
- Add server with:
  - Host: postgres
  - Port: 5432
  - Database: kktweb_app
  - Username: kkt_user
  - Password: kkt_password123

## 🔧 Configuration

### Environment Variables

Copy the Docker environment file:
```bash
cp .env.docker .env
```

Or manually update your `.env` file with:
```env
DATABASE_URL=postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app
```

### Services Included

| Service | Port | Description |
|---------|------|-------------|
| PostgreSQL | 5432 | Main database |
| pgAdmin | 5050 | Database management UI |
| Redis | 6379 | Caching (optional) |

## 🛠 Management Commands

### Start/Stop Services

```bash
# Start all services
docker-compose up -d

# Stop all services
docker-compose down

# Restart a specific service
docker-compose restart postgres

# View logs
docker-compose logs -f postgres
```

### Database Operations

```bash
# Backup database
docker exec kkt_postgres pg_dump -U kkt_user kktweb_app > backup.sql

# Restore database
docker exec -i kkt_postgres psql -U kkt_user kktweb_app < backup.sql

# Access database shell
docker exec -it kkt_postgres psql -U kkt_user -d kktweb_app
```

### Volume Management

```bash
# List volumes
docker volume ls

# Remove all data (⚠️ This will delete all data!)
docker-compose down -v

# Remove only database data
docker volume rm kkt-test_postgres_data
```

## 🔍 Troubleshooting

### Common Issues

1. **Port 5432 already in use**
   ```bash
   # Check what's using the port
   netstat -an | findstr 5432
   
   # Stop local PostgreSQL service
   # Windows: services.msc -> PostgreSQL
   # Or change port in docker-compose.yml
   ```

2. **Container won't start**
   ```bash
   # Check logs
   docker-compose logs postgres
   
   # Remove and recreate
   docker-compose down
   docker-compose up -d
   ```

3. **Permission denied**
   ```bash
   # Reset Docker Desktop
   # Or check Docker Desktop settings
   ```

4. **Database connection refused**
   ```bash
   # Wait for container to be ready
   docker-compose logs postgres | grep "ready to accept connections"
   
   # Check container health
   docker ps
   ```

### Health Checks

```bash
# Check if PostgreSQL is ready
docker exec kkt_postgres pg_isready -U kkt_user -d kktweb_app

# Test connection
docker exec kkt_postgres psql -U kkt_user -d kktweb_app -c "SELECT version();"
```

## 🔄 Development Workflow

### For Backend Development

1. Start database:
   ```bash
   docker-compose up -d postgres
   ```

2. Update your backend `.env`:
   ```env
   DATABASE_URL=postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app
   ```

3. Run your backend application normally

### For Full Docker Development

1. Add your application to `docker-compose.yml`
2. Build and run:
   ```bash
   docker-compose up --build
   ```

## 📊 Monitoring

### Database Size
```sql
SELECT pg_size_pretty(pg_database_size('kktweb_app'));
```

### Active Connections
```sql
SELECT count(*) FROM pg_stat_activity WHERE datname = 'kktweb_app';
```

### Table Sizes
```sql
SELECT 
    schemaname,
    tablename,
    pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as size
FROM pg_tables 
WHERE schemaname = 'public'
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;
```

## 🔐 Security Notes

- Change default passwords in production
- Use environment variables for sensitive data
- Restrict network access in production
- Regular backups recommended

## 📚 Additional Resources

- [PostgreSQL Docker Hub](https://hub.docker.com/_/postgres)
- [pgAdmin Docker Hub](https://hub.docker.com/r/dpage/pgadmin4)
- [Docker Compose Documentation](https://docs.docker.com/compose/)