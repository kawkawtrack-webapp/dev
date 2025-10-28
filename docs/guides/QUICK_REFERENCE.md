# KawKaw Track - Quick Reference Card
## Database & Authentication

---

## 🚀 Start Application

```bash
# Backend Server
cd backend
python main.py

# Access API Docs
http://localhost:8000/docs
```

---

## 🔐 Demo User Credentials

```
Email:    demo@kkt.com
Password: demo123

OR

Username: demo_user
Password: demo123
```

---

## 💾 Database Status

**Type:** SQLite (Active)  
**File:** `backend/kkt_test.db`  
**Tables:** 14 (All created ✅)  
**Users:** 2 (demo_user, jane_doe)

---

## 🔑 Authentication

**Method:** JWT (HS256)  
**Token Expiry:** 30 minutes  
**Password Hash:** bcrypt  

### Endpoints:
- `POST /auth/register` - Create user
- `POST /auth/token` - Login
- `GET /auth/profile` - Get profile (protected)
- `PUT /auth/profile` - Update profile (protected)

---

## 📝 Quick Test

### 1. Login
```bash
curl -X POST "http://localhost:8000/auth/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=demo@kkt.com&password=demo123"
```

**Response:**
```json
{
  "access_token": "eyJhbGc...",
  "token_type": "bearer"
}
```

### 2. Get Profile
```bash
curl -X GET "http://localhost:8000/auth/profile" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

---

## 🐳 Docker (Optional)

### Start PostgreSQL + Redis
```bash
docker-compose up -d
```

### Access pgAdmin
```
URL: http://localhost:5050
Email: admin@kkt.com
Password: admin123
```

### Switch to PostgreSQL
Update `.env`:
```
DATABASE_URL=postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app
```

---

## 🛠️ Useful Commands

```bash
# Check database
cd backend && python check_db.py

# Initialize database
cd backend && python init_db.py

# Seed demo data
cd backend && python seed_users.py

# Verify setup
python verify_database_auth.py

# Test authentication
python test_auth_flow.py
```

---

## 📊 Database Tables

1. users - User accounts
2. badges - Achievements
3. meal_images - Food photos
4. user_health_metrics - Health data
5. nutrition_goals - User targets
6. daily_nutrition_summaries - Daily stats
7. mood_tracking - Emotions
8. water_intake - Hydration
9. exercise_activities - Workouts
10. user_preferences - Settings
11. user_badges - User achievements
12. meals - Meal records
13. food_items - Food components
14. nutrition_data - Nutrition info

---

## ✅ System Status

| Component | Status |
|-----------|--------|
| Database | ✅ Working |
| Auth System | ✅ Working |
| JWT Tokens | ✅ Working |
| Password Hash | ✅ Working |
| Demo User | ✅ Available |
| PDPA Compliance | ✅ Implemented |
| Docker Config | ✅ Ready (not running) |

---

## 🔒 Security Features

- ✅ bcrypt password hashing
- ✅ JWT token authentication
- ✅ 30-minute token expiry
- ✅ PDPA consent tracking
- ✅ OAuth2 password bearer
- ✅ Protected routes
- ✅ CORS configured

---

## 📚 Documentation

- `DATABASE_SETUP_REPORT.md` - Full setup guide
- `DB_AUTH_STATUS.md` - Status report
- `QUICK_REFERENCE.md` - This file

---

## 🚨 Troubleshooting

**Can't login?**
- Use demo@kkt.com / demo123
- Check server is running on port 8000

**Database not found?**
- Run: `python backend/init_db.py`

**Token expired?**
- Login again (tokens last 30 minutes)

**Docker not working?**
- SQLite works fine, Docker is optional
- Or install Docker Desktop

---

## 📞 Quick Support

**Check everything is working:**
```bash
python verify_database_auth.py
```

**View full report:**
```bash
cat DATABASE_SETUP_REPORT.md
```

**API Documentation:**
```
http://localhost:8000/docs
```

---

**Last Updated:** 2025-10-27  
**Status:** ✅ READY FOR USE