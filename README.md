<<<<<<< HEAD
# 🍽️ KawKaw Track - Smart Nutrition & Wellness Tracker

A comprehensive full-stack web application for tracking nutrition, wellness, and lifestyle activities with AI-powered insights and meal recognition capabilities.

![KawKaw Track](https://img.shields.io/badge/Status-Active%20Development-green)
![React](https://img.shields.io/badge/React-18.2.0-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Node.js](https://img.shields.io/badge/Node.js-14%2B-green)

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Running the Application](#-running-the-application)
- [Project Structure](#-project-structure)
- [API Documentation](#-api-documentation)
- [Database Setup](#-database-setup)
- [Docker Setup](#-docker-setup)
- [Environment Variables](#-environment-variables)
- [Contributing](#-contributing)
- [License](#-license)

## ✨ Features

### 🎯 Core Features
- **Smart Dashboard**: Comprehensive overview of nutrition, wellness, and activity metrics
- **AI Meal Recognition**: Upload food images for automatic nutritional analysis using Google Gemini AI
- **Nutrition Tracking**: Detailed macro and micronutrient tracking with visual charts
- **Wellness Journal**: Mood tracking and emotional wellness monitoring
- **Activity Management**: Track daily activities, exercises, and lifestyle habits
- **Rewards System**: Gamified experience with badges and achievements
- **Community Features**: Social aspects with forums and user interactions

### 🤖 AI-Powered Features
- **Meal Scanner**: Camera-based food recognition and nutritional analysis
- **AI Buddy**: Personalized nutrition and wellness coaching
- **Smart Recommendations**: AI-driven meal and activity suggestions
- **Emotion Detection**: Advanced mood analysis and tracking

### 📱 User Experience
- **Responsive Design**: Optimized for desktop, tablet, and mobile devices
- **Demo Mode**: Try the application without registration
- **Real-time Updates**: Live data synchronization and updates
- **Modern UI**: Clean, intuitive interface with smooth animations

## 🛠️ Tech Stack

### Frontend
- **React 18.2.0** - Modern React with hooks and functional components
- **React Router DOM 6.3.0** - Client-side routing
- **Tailwind CSS 3.1.6** - Utility-first CSS framework
- **Framer Motion 12.23.24** - Animation library
- **Lucide React 0.545.0** - Modern icon library
- **React Icons 5.5.0** - Popular icon sets
- **Recharts 3.2.1** - Data visualization and charts
- **React Webcam 7.2.0** - Camera integration

### Backend
- **FastAPI 0.104.1** - Modern Python web framework
- **SQLAlchemy 2.0.23** - SQL toolkit and ORM
- **Uvicorn 0.24.0** - ASGI server
- **Pydantic** - Data validation using Python type annotations
- **Python-Jose** - JWT token handling
- **Passlib** - Password hashing
- **Aiofiles** - Async file operations

### AI & External Services
- **Google Generative AI (Gemini)** - AI-powered meal recognition and analysis
- **FatSecret API** - Nutritional database (optional)
- **Emotion Detection Service** - Custom emotion analysis

### Database
- **SQLite** - Default development database
- **PostgreSQL** - Production database option
- **Redis** - Caching and session management (Docker setup)

### DevOps & Tools
- **Docker & Docker Compose** - Containerization
- **Vite** - Build tool and development server
- **PostCSS & Autoprefixer** - CSS processing
- **ESLint** - Code linting

## 📋 Prerequisites

### System Requirements
- **Node.js** 14.0.0 or higher
- **Python** 3.8 or higher
- **npm** or **yarn** package manager
- **pip** Python package manager
- **Git** for version control

### Optional Requirements
- **Docker Desktop** (for containerized database setup)
- **PostgreSQL** 12+ (for production database)
- **Redis** (for caching - included in Docker setup)

### API Keys Required
- **Google Gemini API Key** - For AI meal recognition
- **FatSecret API Credentials** (optional) - For extended nutritional database

### Development Tools (Recommended)
- **Visual Studio Code** with extensions:
  - ES7+ React/Redux/React-Native snippets
  - Tailwind CSS IntelliSense
  - Python extension
  - Prettier - Code formatter
- **Postman** or **Insomnia** for API testing
- **pgAdmin** for database management (if using PostgreSQL)

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://gitlab.gamuda.app/shaidan/kawkawtrack.git
cd kawkawtrack
```

### 2. Frontend Setup
```bash
# Install frontend dependencies
npm install

# Install additional development dependencies
npm install --save-dev autoprefixer postcss tailwindcss
```

### 3. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt
```

### 4. Database Initialization
```bash
# Initialize SQLite database (default)
cd backend
python init_db.py

# Seed with demo data
python seed_db.py

# Initialize demo user data
python init_demo_data.py
```

## ⚙️ Configuration

### 1. Frontend Environment Variables
Create `.env` file in the root directory:
```env
VITE_GEMINI_API_KEY=your_gemini_api_key_here
VITE_API_BASE_URL=http://localhost:8000
```

### 2. Backend Environment Variables
Create `backend/.env` file:
```env
# Database Configuration
DATABASE_URL=sqlite:///./kkt_test.db

# For PostgreSQL (production)
# DATABASE_URL=postgresql://kkt_user:your_password@localhost:5432/kkt_meals

# API Keys
GEMINI_API_KEY=your_gemini_api_key_here
FATSECRET_CLIENT_ID=your_client_id_here
FATSECRET_CLIENT_SECRET=your_client_secret_here

# Application Settings
DEBUG=True
UPLOAD_DIR=uploads/meal_images
SECRET_KEY=your_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 3. Get Required API Keys

#### Google Gemini API Key
1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Copy the key to your environment variables

#### FatSecret API (Optional)
1. Register at [FatSecret Platform](https://platform.fatsecret.com/api/)
2. Create an application
3. Get your Client ID and Client Secret

## 🏃‍♂️ Running the Application

### Development Mode

#### Option 1: Manual Setup
```bash
# Terminal 1: Start Backend
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

# Terminal 2: Start Frontend
npm start
```

#### Option 2: Docker Setup (Recommended)
```bash
# Start database services
docker-compose up -d

# Start backend
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

# Start frontend
npm start
```

### Access Points
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **pgAdmin** (if using Docker): http://localhost:5050

### Production Build
```bash
# Build frontend for production
npm run build

# Serve backend with production settings
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

## 📁 Project Structure

```
kawkawtrack/
├── 📁 frontend/
│   ├── 📁 public/
│   │   └── index.html
│   ├── 📁 src/
│   │   ├── 📁 components/          # Reusable UI components
│   │   │   ├── 📁 cards/           # Card components
│   │   │   ├── 📁 dashboard/       # Dashboard-specific components
│   │   │   ├── 📁 modals/          # Modal dialogs
│   │   │   └── 📁 landing/         # Landing page components
│   │   ├── 📁 pages/               # Page components
│   │   │   ├── DashboardPage.jsx
│   │   │   ├── MealScannerPage.jsx
│   │   │   ├── JoyMoodPage.jsx
│   │   │   └── ...
│   │   ├── 📁 contexts/            # React contexts
│   │   │   ├── AuthContext.jsx
│   │   │   └── ThemeContext.jsx
│   │   ├── 📁 services/            # API services
│   │   ├── 📁 utils/               # Utility functions
│   │   ├── 📁 assets/              # Static assets
│   │   └── App.jsx
│   ├── package.json
│   └── tailwind.config.js
├── 📁 backend/
│   ├── 📁 routers/                 # API route handlers
│   │   ├── auth.py
│   │   ├── dashboard.py
│   │   ├── nutrition.py
│   │   ├── emotion_detection.py
│   │   └── ...
│   ├── 📁 services/                # Business logic services
│   │   ├── meal_recognition.py
│   │   ├── emotion_detection_service.py
│   │   └── image_service.py
│   ├── 📁 db/                      # Database configuration
│   ├── 📁 uploads/                 # File uploads
│   ├── models.py                   # Database models
│   ├── main.py                     # FastAPI application
│   ├── config.py                   # Configuration settings
│   └── requirements.txt
├── 📁 docs/                        # Documentation
│   ├── DATABASE_ERD.md
│   ├── DOCKER_SETUP.md
│   └── POSTGRESQL_SETUP.md
├── 📁 docker/                      # Docker configuration
├── docker-compose.yml
├── .env.example
└── README.md
```

## 📚 API Documentation

### Authentication Endpoints
- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `POST /auth/demo-login` - Demo mode login
- `GET /auth/me` - Get current user

### Nutrition Endpoints
- `POST /nutrition/scan-meal` - Upload and analyze meal image
- `GET /nutrition/meals` - Get user's meal history
- `GET /nutrition/stats` - Get nutrition statistics

### Dashboard Endpoints
- `GET /dashboard/overview` - Get dashboard data
- `GET /dashboard/recent-activities` - Get recent activities

### Emotion Detection
- `POST /emotion/detect` - Analyze emotion from image
- `GET /emotion/history` - Get emotion tracking history

For complete API documentation, visit http://localhost:8000/docs when running the backend.

## 🗄️ Database Setup

### SQLite (Default - Development)
SQLite is used by default for development. No additional setup required.

### PostgreSQL (Production)
For detailed PostgreSQL setup instructions, see [POSTGRESQL_SETUP.md](POSTGRESQL_SETUP.md).

#### Quick PostgreSQL Setup
```bash
# Install PostgreSQL
# Windows: Download from postgresql.org
# macOS: brew install postgresql
# Ubuntu: sudo apt install postgresql

# Create database and user
sudo -u postgres psql
CREATE DATABASE kkt_meals;
CREATE USER kkt_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE kkt_meals TO kkt_user;
```

### Database Migrations
```bash
cd backend
python migrate_db.py  # Run database migrations
python seed_db.py     # Seed with initial data
```

## 🐳 Docker Setup

For complete Docker setup instructions, see [DOCKER_SETUP.md](DOCKER_SETUP.md).

### Quick Docker Start
```bash
# Start all services (PostgreSQL, pgAdmin, Redis)
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Docker Services
- **PostgreSQL**: Database server (port 5432)
- **pgAdmin**: Database management UI (port 5050)
- **Redis**: Caching service (port 6379)

## 🔐 Environment Variables

### Frontend (.env)
```env
VITE_GEMINI_API_KEY=your_gemini_api_key
VITE_API_BASE_URL=http://localhost:8000
```

### Backend (backend/.env)
```env
# Database
DATABASE_URL=sqlite:///./kkt_test.db

# Security
SECRET_KEY=your_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# External APIs
GEMINI_API_KEY=your_gemini_api_key
FATSECRET_CLIENT_ID=your_fatsecret_client_id
FATSECRET_CLIENT_SECRET=your_fatsecret_client_secret

# Application
DEBUG=True
UPLOAD_DIR=uploads/meal_images
```

## 🧪 Testing

### Frontend Testing
```bash
# Run tests
npm test

# Run tests with coverage
npm test -- --coverage
```

### Backend Testing
```bash
cd backend
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest
```

## 📱 Demo Mode

The application includes a demo mode that allows users to explore features without registration:

1. Visit the landing page
2. Click "Start Demo"
3. Explore all features with pre-populated demo data

Demo mode includes:
- Sample meal data
- Mock nutrition statistics
- Simulated AI responses
- Example wellness journal entries

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines
- Follow React best practices and hooks patterns
- Use TypeScript for new components (migration in progress)
- Follow PEP 8 for Python code
- Write tests for new features
- Update documentation for API changes

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support & Troubleshooting

### Common Issues

#### Frontend Issues
- **Port 3000 already in use**: Kill the process or use a different port
- **Module not found**: Run `npm install` to install dependencies
- **API connection failed**: Ensure backend is running on port 8000

#### Backend Issues
- **Database connection error**: Check DATABASE_URL in .env file
- **Import errors**: Ensure virtual environment is activated
- **Permission denied**: Check file permissions for uploads directory

#### API Key Issues
- **Gemini API errors**: Verify API key is valid and has sufficient quota
- **FatSecret API errors**: Check client ID and secret configuration

### Getting Help
- Check the [Issues](https://gitlab.gamuda.app/shaidan/kawkawtrack/-/issues) page
- Review API documentation at http://localhost:8000/docs
- Contact the development team

## 🚀 Deployment

### Frontend Deployment
```bash
# Build for production
npm run build

# Deploy to your hosting service
# (Netlify, Vercel, AWS S3, etc.)
```

### Backend Deployment
```bash
# Install production dependencies
pip install -r requirements.txt

# Run with production ASGI server
uvicorn main:app --host 0.0.0.0 --port 8000

# Or use gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

---

**Made with ❤️ by the KawKaw Track Team**

For more information, visit our [GitLab repository](https://gitlab.gamuda.app/shaidan/kawkawtrack-web).
