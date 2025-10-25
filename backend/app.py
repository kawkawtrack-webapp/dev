from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import json
import os
from datetime import datetime
import hashlib

app = FastAPI(title="KawKawTrack API", version="1.0.0")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data models
class UserRegistration(BaseModel):
    username: str
    email: str
    password: str
    fullName: str

class UserLogin(BaseModel):
    email: str
    password: str

# Simple file-based storage (for development)
USERS_FILE = "users.json"

def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=2)

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

@app.get("/")
async def root():
    return {"message": "KawKawTrack API is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/api/auth/register")
async def register_user(user: UserRegistration):
    users = load_users()
    
    # Check if user already exists
    if user.email in users:
        raise HTTPException(status_code=400, detail="User already exists")
    
    # Create new user
    hashed_password = hash_password(user.password)
    users[user.email] = {
        "username": user.username,
        "email": user.email,
        "fullName": user.fullName,
        "password": hashed_password,
        "created_at": datetime.now().isoformat()
    }
    
    save_users(users)
    
    return {
        "message": "User registered successfully",
        "user": {
            "username": user.username,
            "email": user.email,
            "fullName": user.fullName
        }
    }

@app.post("/api/auth/login")
async def login_user(credentials: UserLogin):
    users = load_users()
    
    if credentials.email not in users:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    user = users[credentials.email]
    hashed_password = hash_password(credentials.password)
    
    if user["password"] != hashed_password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    return {
        "message": "Login successful",
        "user": {
            "username": user["username"],
            "email": user["email"],
            "fullName": user["fullName"]
        },
        "token": "mock_jwt_token_" + user["email"]
    }

@app.get("/api/users/profile")
async def get_user_profile():
    # Mock endpoint for user profile
    return {
        "username": "demo_user",
        "email": "demo@example.com",
        "fullName": "Demo User"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)