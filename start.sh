#!/bin/bash

# KawKaw Track - Development Startup Script
# This script sets up and starts both frontend and backend services

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# ASCII Art Logo
echo -e "${CYAN}"
cat << "EOF"
╦╔═╔═╗╦ ╦╦╔═╔═╗╦ ╦  ╔╦╗╦═╗╔═╗╔═╗╦╔═
╠╩╗╠═╣║║║╠╩╗╠═╣║║║   ║ ╠╦╝╠═╣║  ╠╩╗
╩ ╩╩ ╩╚╩╝╩ ╩╩ ╩╚╩╝   ╩ ╩╚═╩ ╩╚═╝╩ ╩
EOF
echo -e "${NC}"

echo -e "${BLUE}🚀 KawKaw Track Development Environment Setup${NC}"
echo "=================================================="

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to print colored messages
print_status() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

# Check prerequisites
echo -e "${PURPLE}🔍 Checking Prerequisites...${NC}"

# Check Node.js
if command_exists node; then
    NODE_VERSION=$(node --version)
    print_status "Node.js found: $NODE_VERSION"

    # Check if version is >= 14
    NODE_MAJOR=$(echo $NODE_VERSION | cut -d'.' -f1 | sed 's/v//')
    if [ "$NODE_MAJOR" -lt 14 ]; then
        print_error "Node.js version 14 or higher is required. Current: $NODE_VERSION"
        exit 1
    fi
else
    print_error "Node.js is not installed. Please install Node.js 14+ first."
    exit 1
fi

# Check npm
if command_exists npm; then
    NPM_VERSION=$(npm --version)
    print_status "npm found: $NPM_VERSION"
else
    print_error "npm is not installed. Please install npm first."
    exit 1
fi

# Check Python
if command_exists python3; then
    PYTHON_VERSION=$(python3 --version)
    print_status "Python found: $PYTHON_VERSION"
elif command_exists python; then
    PYTHON_VERSION=$(python --version)
    print_status "Python found: $PYTHON_VERSION"
    alias python3=python
else
    print_error "Python 3.8+ is not installed. Please install Python first."
    exit 1
fi

# Check pip
if command_exists pip3; then
    PIP_VERSION=$(pip3 --version)
    print_status "pip found: $PIP_VERSION"
elif command_exists pip; then
    PIP_VERSION=$(pip --version)
    print_status "pip found: $PIP_VERSION"
    alias pip3=pip
else
    print_error "pip is not installed. Please install pip first."
    exit 1
fi

echo ""

# Environment setup
print_info "Setting up environment..."

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    if [ -f "env.example" ]; then
        print_info "Creating .env file from template..."
        cp env.example .env
        print_warning "Please edit .env file with your actual configuration values!"
    else
        print_warning ".env file not found and no template available. Creating basic .env..."
        cat > .env << EOF
NODE_ENV=development
REACT_APP_API_URL=http://localhost:8000
SECRET_KEY=dev-secret-key-change-in-production
DATABASE_URL=sqlite:///./kawkaw_track.db
DEBUG=true
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
EOF
    fi
else
    print_status ".env file already exists"
fi

# Frontend setup
echo -e "${PURPLE}📦 Setting up Frontend...${NC}"

if [ ! -d "node_modules" ]; then
    print_info "Installing frontend dependencies..."
    npm install
    if [ $? -eq 0 ]; then
        print_status "Frontend dependencies installed successfully"
    else
        print_error "Failed to install frontend dependencies"
        exit 1
    fi
else
    print_status "Frontend dependencies already installed"

    # Check for outdated packages
    print_info "Checking for updates..."
    npm outdated || true
fi

# Backend setup
echo -e "${PURPLE}🐍 Setting up Backend...${NC}"

cd backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    print_info "Creating Python virtual environment..."
    python3 -m venv venv
    print_status "Virtual environment created"
fi

# Activate virtual environment
source venv/bin/activate || source venv/Scripts/activate 2>/dev/null || {
    print_error "Failed to activate virtual environment"
    exit 1
}
print_status "Virtual environment activated"

# Install Python dependencies
if [ -f "requirements.txt" ]; then
    print_info "Installing Python dependencies..."
    pip3 install -r requirements.txt
    if [ $? -eq 0 ]; then
        print_status "Python dependencies installed successfully"
    else
        print_error "Failed to install Python dependencies"
        exit 1
    fi
else
    print_warning "requirements.txt not found"
fi

# Initialize database
if [ -f "init_db.py" ]; then
    print_info "Initializing database..."
    python3 init_db.py
    print_status "Database initialized"
else
    print_warning "Database initialization script not found"
fi

cd ..

# Security check
echo -e "${PURPLE}🔐 Running Security Checks...${NC}"

print_info "Checking for npm vulnerabilities..."
npm audit --audit-level=moderate || {
    print_warning "Security vulnerabilities found. Run 'npm audit fix' to resolve them."
}

# Create logs directory
if [ ! -d "backend/logs" ]; then
    mkdir -p backend/logs
    print_status "Created logs directory"
fi

# Create uploads directory
if [ ! -d "backend/uploads" ]; then
    mkdir -p backend/uploads
    print_status "Created uploads directory"
fi

# Final setup
echo ""
echo -e "${GREEN}🎉 Setup Complete!${NC}"
echo "=================================="

print_info "Your development environment is ready!"
echo ""
echo -e "${CYAN}To start the application:${NC}"
echo ""
echo -e "  ${YELLOW}Frontend (React):${NC}"
echo -e "    ${BLUE}npm start${NC}                    # Starts on http://localhost:3000"
echo ""
echo -e "  ${YELLOW}Backend (FastAPI):${NC}"
echo -e "    ${BLUE}cd backend${NC}"
echo -e "    ${BLUE}source venv/bin/activate${NC}    # Activate virtual environment"
echo -e "    ${BLUE}python main.py${NC}              # Starts on http://localhost:8000"
echo ""
echo -e "  ${YELLOW}Or use the convenience scripts:${NC}"
echo -e "    ${BLUE}npm run dev${NC}                 # Start frontend"
echo -e "    ${BLUE}./start-backend.sh${NC}         # Start backend (if available)"
echo ""
echo -e "${CYAN}Useful commands:${NC}"
echo -e "  ${BLUE}npm run lint${NC}                # Check code quality"
echo -e "  ${BLUE}npm run test${NC}                # Run tests"
echo -e "  ${BLUE}npm run build${NC}               # Build for production"
echo -e "  ${BLUE}npm run security:check${NC}      # Security audit"
echo ""
echo -e "${CYAN}Documentation:${NC}"
echo -e "  ${BLUE}Frontend:${NC} http://localhost:3000"
echo -e "  ${BLUE}Backend API:${NC} http://localhost:8000/docs"
echo -e "  ${BLUE}Project Docs:${NC} See docs/architecture/PROJECT_STRUCTURE.md"
echo ""

# Check for additional setup requirements
if grep -q "your-.*-key" .env 2>/dev/null; then
    echo -e "${YELLOW}⚠️  IMPORTANT: Update API keys in .env file${NC}"
    echo -e "   Edit .env and replace placeholder values with actual keys"
    echo ""
fi

if [ ! -f "backend/.env" ]; then
    print_info "Consider creating a separate backend/.env file for backend-specific configuration"
fi

echo -e "${GREEN}Happy coding! 🚀${NC}"
