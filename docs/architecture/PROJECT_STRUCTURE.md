# KawKaw Track - Project Structure Documentation

**Version:** 2.0  
**Last Updated:** 2025-10-27  
**Status:** ✅ Restructured & Organized

---

## 📁 Project Structure

```
KKT-Test-1/
│
├── 📂 backend/                          # Backend API (FastAPI + Python)
│   ├── 📂 db/                           # Database configuration
│   │   ├── database.py                  # SQLAlchemy setup & connection
│   │   └── __init__.py
│   │
│   ├── 📂 routers/                      # API route handlers
│   │   ├── auth.py                      # Authentication endpoints
│   │   ├── badges.py                    # Badges & achievements
│   │   ├── dashboard.py                 # Dashboard data
│   │   ├── demo.py                      # Demo endpoints
│   │   ├── emotion_detection.py         # Emotion tracking
│   │   ├── food_scanner.py              # Food recognition
│   │   ├── health.py                    # Health metrics
│   │   └── nutrition.py                 # Nutrition tracking
│   │
│   ├── 📂 services/                     # Business logic services
│   │   └── [AI services, integrations]
│   │
│   ├── 📂 utils/                        # Utility functions
│   │   └── [Helper functions]
│   │
│   ├── 📂 scripts/                      # Database & utility scripts
│   │   ├── check_db.py                  # Database verification
│   │   ├── init_db.py                   # Initialize database
│   │   ├── migrate_db.py                # Database migrations
│   │   ├── create_mock_users.py         # Generate 10 test users
│   │   ├── create_full_mock_data.py     # Comprehensive mock data
│   │   ├── create_simple_mock_data.py   # Quick test data
│   │   ├── seed_db.py                   # Seed database
│   │   ├── seed_users.py                # Seed users
│   │   └── init_demo_data.py            # Demo data setup
│   │
│   ├── 📂 tests/                        # Backend tests
│   │   ├── test_auth_offline.py         # Auth tests (offline)
│   │   ├── test_login.py                # Login API tests
│   │   └── test_nutrition_apis.py       # Nutrition API tests
│   │
│   ├── 📂 uploads/                      # User uploaded files
│   ├── 📂 logs/                         # Application logs
│   ├── 📂 archive/                      # Old/deprecated files
│   │
│   ├── main.py                          # ⭐ Main FastAPI application
│   ├── models.py                        # SQLAlchemy database models
│   ├── config.py                        # Application configuration
│   ├── requirements.txt                 # Python dependencies
│   ├── kawkaw_track.db                  # 🗄️ Main database (SQLite)
│   └── __init__.py
│
├── 📂 src/                              # Frontend source (React + Vite)
│   ├── 📂 components/                   # React components
│   ├── 📂 pages/                        # Page components
│   ├── 📂 hooks/                        # Custom React hooks
│   ├── 📂 utils/                        # Frontend utilities
│   ├── 📂 services/                     # API services
│   ├── 📂 assets/                       # Images, icons, etc.
│   └── App.jsx                          # Main React component
│
├── 📂 public/                           # Static public files
│   ├── index.html
│   └── [Static assets]
│
├── 📂 documentation/                    # 📚 Project documentation
│   ├── FINAL_SUMMARY.md                 # Complete project summary
│   ├── QUICK_REFERENCE.md               # Quick start guide
│   ├── DATABASE_SETUP_REPORT.md         # Database setup details
│   ├── DB_AUTH_STATUS.md                # Authentication status
│   ├── CLEANUP_SUMMARY.md               # Cleanup process
│   ├── COMMUNITY_FORUM_GUIDE.md         # Forum implementation guide
│   │
│   └── 📂 archive/                      # Old documentation
│       ├── AGENTIX_SUMMARY.txt
│       └── COMPLETION_SUMMARY.txt
│
├── 📂 scripts/                          # Project-wide scripts
│   ├── 📂 setup/                        # Setup scripts
│   │   ├── setup-env.bat                # Environment setup (Windows)
│   │   ├── setup-env.sh                 # Environment setup (Unix)
│   │   ├── setup-gemini.bat             # Gemini API setup
│   │   └── check-setup.bat              # Verify setup
│   │
│   └── 📂 testing/                      # Testing scripts
│       ├── test_auth_flow.py            # Authentication flow test
│       ├── verify_database_auth.py      # Database & auth verification
│       ├── test_agents.py               # AI agent tests
│       └── verify-gemini.py             # Gemini API verification
│
├── 📂 docker/                           # Docker configuration
│   ├── 📂 init-scripts/                 # Database init scripts
│   │   └── 01-init-database.sql         # PostgreSQL initialization
│   └── [Docker files]
│
├── 📂 assets/                           # Project assets (test files, images)
│   ├── test_food_enhanced.svg
│   ├── test_food_image.svg
│   ├── test_meal_image.svg
│   └── test_nasi_lemak.svg
│
├── 📂 docs/                             # Additional documentation
├── 📂 logs/                             # Application logs
├── 📂 uploads/                          # User uploads
├── 📂 build/                            # Build output
├── 📂 node_modules/                     # Node dependencies (gitignored)
│
├── 📄 README.md                         # ⭐ Main project README
├── 📄 PROJECT_STRUCTURE.md              # ⭐ This file
│
├── 📄 .env                              # Environment variables (gitignored)
├── 📄 env.example                       # Environment template
│
├── 📄 package.json                      # Node.js dependencies
├── 📄 package-lock.json                 # Locked dependencies
│
├── 📄 vite.config.js                    # Vite configuration
├── 📄 tailwind.config.js                # Tailwind CSS config
├── 📄 postcss.config.js                 # PostCSS config
├── 📄 jsconfig.json                     # JavaScript config
├── 📄 components.json                   # Component library config
│
├── 📄 docker-compose.yml                # Docker Compose setup
├── 📄 .dockerignore                     # Docker ignore file
├── 📄 .gitignore                        # Git ignore file
├── 📄 .gitlab-ci.yml                    # GitLab CI/CD
│
├── 📄 RUN-APP.bat                       # Quick start script (Windows)
├── 📄 START-APP.bat                     # Start application (Windows)
├── 📄 start.bat                         # Alternative start script
├── 📄 start.sh                          # Start script (Unix)
│
└── 📄 diagnose-error.html               # Error diagnosis page
```

---

## 🗄️ Database Structure

### Current Setup
- **Type:** SQLite
- **Location:** `backend/kawkaw_track.db`
- **Size:** ~152 KB
- **Tables:** 14

### Tables (14 total):

1. **users** - User accounts & profiles
2. **badges** - Achievement system
3. **meal_images** - Food photos
4. **user_health_metrics** - Health tracking (weight, body fat, vitals)
5. **nutrition_goals** - Daily nutrition targets
6. **daily_nutrition_summaries** - Daily aggregated statistics
7. **mood_tracking** - Emotional wellness tracking
8. **water_intake** - Hydration logs
9. **exercise_activities** - Workout tracking
10. **user_preferences** - Application settings
11. **user_badges** - User achievement progress
12. **meals** - Meal records
13. **food_items** - Individual food components
14. **nutrition_data** - Nutritional information

---

## 🚀 Quick Start

### 1. Backend Setup

```bash
# Navigate to backend
cd backend

# Install dependencies
pip install -r requirements.txt

# Check database
python scripts/check_db.py

# Start server
python main.py
```

**Server:** http://localhost:8000  
**API Docs:** http://localhost:8000/docs

### 2. Frontend Setup

```bash
# Install dependencies
npm install

# Start development server
npm run dev
```

**Frontend:** http://localhost:5173

---

## 🔐 Authentication

### Test Users (10 Available)

**Login with any:**
- Email: `john.smith@example.com`
- Password: `password123`

**All users:**
- john.smith@example.com
- sarah.jones@example.com
- mike.chen@example.com
- emily.tan@example.com
- david.lee@example.com
- lisa.wong@example.com
- james.kumar@example.com
- amy.lim@example.com
- ryan.ng@example.com
- jessica.tan@example.com

**Password for all:** `password123`

---

## 📜 Available Scripts

### Backend Scripts (`backend/scripts/`)

| Script | Description | Usage |
|--------|-------------|-------|
| `check_db.py` | Verify database structure | `python scripts/check_db.py` |
| `init_db.py` | Initialize database tables | `python scripts/init_db.py` |
| `create_mock_users.py` | Create 10 test users | `python scripts/create_mock_users.py` |
| `create_simple_mock_data.py` | Generate test data (14 days) | `python scripts/create_simple_mock_data.py` |
| `create_full_mock_data.py` | Comprehensive mock data | `python scripts/create_full_mock_data.py` |
| `seed_db.py` | Seed database with data | `python scripts/seed_db.py` |
| `migrate_db.py` | Run database migrations | `python scripts/migrate_db.py` |

### Testing Scripts (`backend/tests/`)

| Script | Description | Usage |
|--------|-------------|-------|
| `test_auth_offline.py` | Test auth without server | `python tests/test_auth_offline.py` |
| `test_login.py` | Test login API | `python tests/test_login.py` |
| `test_nutrition_apis.py` | Test nutrition APIs | `python tests/test_nutrition_apis.py` |

### Setup Scripts (`scripts/setup/`)

| Script | Description | Platform |
|--------|-------------|----------|
| `setup-env.bat` | Environment setup | Windows |
| `setup-env.sh` | Environment setup | Unix/Linux |
| `setup-gemini.bat` | Gemini API setup | Windows |
| `check-setup.bat` | Verify setup | Windows |

### Testing Scripts (`scripts/testing/`)

| Script | Description |
|--------|-------------|
| `test_auth_flow.py` | Full auth flow test |
| `verify_database_auth.py` | Database & auth verification |
| `test_agents.py` | AI agent testing |
| `verify-gemini.py` | Gemini API verification |

---

## 📚 Documentation

### Main Documentation (`documentation/`)

1. **FINAL_SUMMARY.md** - Complete project summary
2. **QUICK_REFERENCE.md** - Quick commands & reference
3. **DATABASE_SETUP_REPORT.md** - Detailed database setup
4. **DB_AUTH_STATUS.md** - Authentication status & tests
5. **CLEANUP_SUMMARY.md** - Cleanup & organization details
6. **COMMUNITY_FORUM_GUIDE.md** - Forum implementation guide (21 KB)
   - Database schema for 8 forum tables
   - API recommendations (Discourse, NodeBB, etc.)
   - React templates & components
   - Complete implementation guide

### Archived Documentation (`documentation/archive/`)
- Old summaries and deprecated docs

---

## 🔧 Configuration Files

### Environment Variables
- `.env` - Environment configuration (gitignored)
- `env.example` - Template with all variables

### Key Configuration Files
- `backend/config.py` - Backend configuration
- `vite.config.js` - Vite build configuration
- `tailwind.config.js` - Tailwind CSS styling
- `docker-compose.yml` - Docker services

---

## 🐳 Docker Setup

### Services Configured (Not Running)
1. **PostgreSQL** - Port 5432
2. **pgAdmin** - Port 5050 (Web UI)
3. **Redis** - Port 6379 (Caching)

### Start Docker Services
```bash
docker-compose up -d
```

### Switch to PostgreSQL
Update `.env`:
```
DATABASE_URL=postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app
```

---

## 🎯 Development Workflow

### 1. Start Backend
```bash
cd backend
python main.py
```

### 2. Start Frontend
```bash
npm run dev
```

### 3. Access Application
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### 4. Test Login
- Go to login page
- Use: `john.smith@example.com` / `password123`

---

## 📊 Project Statistics

| Metric | Count |
|--------|-------|
| Database Tables | 14 |
| Mock Users | 10 |
| API Endpoints | 30+ |
| Backend Routes | 8 modules |
| Documentation Files | 6 |
| Test Scripts | 6 |
| Setup Scripts | 4 |
| Total Lines of Code | 5000+ |

---

## 🔄 Recent Changes (v2.0)

### Restructured (2025-10-27)
✅ Moved documentation to `documentation/` folder  
✅ Organized scripts into `scripts/` with subfolders  
✅ Created `backend/scripts/` for database scripts  
✅ Created `backend/tests/` for test files  
✅ Moved assets to `assets/` folder  
✅ Archived old files  
✅ Created comprehensive structure documentation  

### Fixed & Cleaned
✅ Authentication system working  
✅ 10 mock users created  
✅ Single clean database  
✅ No hardcoded paths  
✅ All references updated  

---

## 🚨 Important Notes

### Security
⚠️ **SECRET_KEY** - Change default for production  
⚠️ **SQLite** - Consider PostgreSQL for production  
⚠️ **HTTPS** - Required for production deployment  

### Database
✅ Single database: `backend/kawkaw_track.db`  
✅ 10 users ready for testing  
✅ All tables properly configured  

### Authentication
✅ JWT tokens (30-minute expiry)  
✅ bcrypt password hashing  
✅ PDPA compliant  
✅ OAuth2 ready (Google, Facebook)  

---

## 📞 Support & Help

### Check System Status
```bash
python scripts/testing/verify_database_auth.py
```

### View Database
```bash
cd backend
python scripts/check_db.py
```

### Test Authentication
```bash
cd backend
python tests/test_auth_offline.py
```

### API Documentation
Visit: http://localhost:8000/docs

---

## 🎓 Next Steps

### Immediate
1. ✅ Backend server running
2. ✅ Frontend development ready
3. ✅ Test users available
4. ✅ Database configured

### Short Term
1. ⏳ Generate comprehensive mock data
2. ⏳ Implement community forum
3. ⏳ Build React components
4. ⏳ Add real-time features

### Production Preparation
1. 🔒 Update security keys
2. 🗄️ Switch to PostgreSQL
3. 🌐 Enable HTTPS
4. 📊 Set up monitoring
5. 🔄 Implement CI/CD

---

## 📝 Version History

### v2.0 (2025-10-27)
- Complete project restructuring
- Organized files into logical folders
- Created comprehensive documentation
- Fixed authentication issues
- Created 10 mock users
- Cleaned up old files

### v1.0 (Initial)
- Basic project setup
- FastAPI backend
- React frontend
- Initial database schema

---

**Status:** ✅ Ready for Development  
**Database:** Operational  
**Authentication:** Working  
**Documentation:** Complete  

For more details, see:
- `documentation/QUICK_REFERENCE.md` - Quick commands
- `documentation/FINAL_SUMMARY.md` - Complete summary
- `documentation/DATABASE_SETUP_REPORT.md` - Database guide