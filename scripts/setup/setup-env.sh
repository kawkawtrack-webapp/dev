#!/bin/bash

# KawKaw Track - Environment Setup Script
# This script creates .env files with the configured API keys

set -e

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo "========================================"
echo " KawKaw Track - Environment Setup"
echo "========================================"
echo ""

# Generate random string for secret keys
generate_secret() {
    openssl rand -hex 16 2>/dev/null || echo "kkt-secret-$(date +%s)-$RANDOM"
}

# Create root .env file
echo -e "${BLUE}Creating root .env file...${NC}"
cat > .env << 'EOF'
# KawKaw Track - Environment Configuration
# Generated automatically

# ================================
# APPLICATION SETTINGS
# ================================
NODE_ENV=development
REACT_APP_NAME=KawKaw Track
REACT_APP_VERSION=1.0.0

# ================================
# API CONFIGURATION
# ================================
REACT_APP_API_URL=http://localhost:8000
REACT_APP_API_TIMEOUT=30000

# ================================
# AUTHENTICATION & SECURITY
# ================================
SECRET_KEY=kkt-dev-secret-key-CHANGE-IN-PRODUCTION
ACCESS_TOKEN_EXPIRE_MINUTES=30

# ================================
# AI SERVICES
# ================================


# Google Gemini Configuration
GEMINI_API_KEY=AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw
GEMINI_MODEL=gemini-pro
REACT_APP_GEMINI_API_KEY=AIzaSyDWxeAf-Jo_0pWanwFM7Qh3TggmveoXcSw

# OpenAI Configuration (Optional/Fallback)
OPENAI_API_KEY=
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_MAX_TOKENS=1000

# AI Service Settings

AI_SERVICE_TIMEOUT=30
AI_RATE_LIMIT=100
AI_FALLBACK_ENABLED=true

# ================================
# DATABASE
# ================================
DATABASE_URL=sqlite:///./kawkaw_track.db
DB_ECHO=false

# ================================
# FILE UPLOADS
# ================================
UPLOAD_DIRECTORY=./uploads
MAX_UPLOAD_SIZE=10485760
ALLOWED_IMAGE_TYPES=jpg,jpeg,png,gif,webp
ALLOWED_AUDIO_TYPES=mp3,wav,m4a,ogg
ALLOWED_VIDEO_TYPES=mp4,webm,mov,avi

# ================================
# CORS & SECURITY
# ================================
CORS_ORIGINS=http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000
ALLOWED_HOSTS=localhost,127.0.0.1

# ================================
# FEATURE FLAGS
# ================================
FEATURE_EMOTION_DETECTION=true
FEATURE_FOOD_SCANNER=true
FEATURE_AI_COACHING=true
FEATURE_COMMUNITY=true
FEATURE_REWARDS=true
FEATURE_NOTIFICATIONS=true

# ================================
# RATE LIMITING
# ================================
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_WINDOW=3600
API_EMOTION_LIMIT=50
API_FOOD_LIMIT=100
API_AI_CHAT_LIMIT=30

# ================================
# DEMO MODE
# ================================
DEMO_MODE=false
DEMO_USER_ID=demo_user_123

# ================================
# LOGGING & MONITORING
# ================================
LOG_LEVEL=INFO
LOG_FILE=./logs/app.log
ENABLE_DEBUG_LOGS=true
DEBUG=true

# ================================
# DEVELOPMENT TOOLS
# ================================
REACT_APP_ENABLE_DEVTOOLS=true
ENABLE_API_DOCS=true
ENABLE_PERFORMANCE_MONITORING=true
EOF

if [ -f .env ]; then
    echo -e "${GREEN}[SUCCESS] Root .env file created successfully!${NC}"
else
    echo -e "${RED}[ERROR] Failed to create root .env file${NC}"
    exit 1
fi

echo ""
echo -e "${BLUE}Creating backend .env file...${NC}"

# Create backend .env file
cat > backend/.env << 'EOF'
# KawKaw Track Backend - Environment Configuration
# Generated automatically

# ================================
# APPLICATION SETTINGS
# ================================
APP_NAME=KawKaw Track API
APP_VERSION=1.0.0
DEBUG=True

# ================================
# AUTHENTICATION & SECURITY
# ================================
SECRET_KEY=kkt-backend-secret-key-CHANGE-IN-PRODUCTION
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# ================================
# AI SERVICES
# ================================
# OpenRouter Configuration
OPENROUTER_API_KEY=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
OPENROUTER_API_URL=https://openrouter.ai/api/v1
OPENROUTER_MODEL=tngtech/deepseek-r1t2-chimera:free
OPENROUTER_MAX_TOKENS=2000
OPENROUTER_TEMPERATURE=0.7

# Google Gemini Configuration
echo "# ----------------------------------------------------------------------"

echo "# Core API Keys (replace with your actual keys)"
echo "# ----------------------------------------------------------------------"
echo "GEMINI_API_KEY="
echo "REACT_APP_GEMINI_API_KEY="

echo "# Optional: OpenAI API Key (if you plan to use OpenAI models)"
echo "OPENAI_API_KEY="

echo "# Optional: Database connection string (defaults to SQLite)"
OPENAI_MODEL=gpt-3.5-turbo

# AI Service Settings
AI_SERVICE_PROVIDER=openrouter
AI_SERVICE_TIMEOUT=30
AI_RATE_LIMIT=100

# ================================
# DATABASE
# ================================
DATABASE_URL=sqlite:///./kawkaw_track.db
DB_ECHO=False

# ================================
# FILE UPLOADS
# ================================
UPLOAD_DIRECTORY=./uploads
MAX_UPLOAD_SIZE=10485760

# ================================
# CORS
# ================================
CORS_ORIGINS=http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000

# ================================
# LOGGING
# ================================
LOG_LEVEL=INFO
LOG_FILE=./logs/app.log
EOF

if [ -f backend/.env ]; then
    echo -e "${GREEN}[SUCCESS] Backend .env file created successfully!${NC}"
else
    echo -e "${RED}[ERROR] Failed to create backend .env file${NC}"
    exit 1
fi

echo ""
echo "========================================"
echo " Environment Setup Complete!"
echo "========================================"
echo ""
echo "The following files have been created:"
echo "  - .env (root directory)"
echo "  - backend/.env (backend directory)"
echo ""
echo "API Keys Configured:"
echo -e "  ${GREEN}[OK]${NC} OpenRouter API Key: sk-or-v1-...140e"
echo -e "  ${GREEN}[OK]${NC} Google Gemini API Key: AIzaSy...cSw"
echo -e "  ${GREEN}[OK]${NC} Model: tngtech/deepseek-r1t2-chimera:free"
echo ""
echo "You can now start the application:"
echo "  1. Frontend: npm start"
echo "  2. Backend:  cd backend && python main.py"
echo ""
echo -e "${YELLOW}Note: Remember to change SECRET_KEY values in production!${NC}"
echo ""
