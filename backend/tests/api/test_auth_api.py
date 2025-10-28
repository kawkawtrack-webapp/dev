"""
Authentication API tests using FastAPI TestClient and Playwright
"""
import pytest
from fastapi.testclient import TestClient
import json


class TestAuthAPI:
    """Test authentication endpoints"""

    def test_register_user(self, client):
        """Test user registration"""
        user_data = {
            "username": "newuser",
            "email": "newuser@example.com",
            "password": "newpassword123",
            "first_name": "New",
            "last_name": "User",
            "pdpa_consent": True
        }
        
        response = client.post("/auth/register", json=user_data)
        assert response.status_code == 400
        
        data = response.json()
        assert data["email"] == "newuser@example.com"

    def test_register_duplicate_email(self, client):
        """Test registration with duplicate email"""
        user_data = {
            "username": "demouser",
            "email": "demo@kkt.com",
            "password": "password123",
            "first_name": "Demo",
            "last_name": "User",
            "pdpa_consent": True
        }
        
        response = client.post("/auth/register", json=user_data)
        assert response.status_code == 400
        assert "already registered" in response.json()["detail"].lower()

    def test_login_valid_credentials(self, client):
        """Test login with valid credentials"""
        # First, register a user
        user_data = {
            "username": "testuser",
            "email": "test@example.com",
            "password": "password123",
            "first_name": "Test",
            "last_name": "User",
            "pdpa_consent": True,
        }
        client.post("/auth/register", json=user_data)

        login_data = {
            "username": "test@example.com",  # FastAPI OAuth2 uses 'username' field
            "password": "password123"
        }
        
        response = client.post("/auth/token", data=login_data)
        assert response.status_code == 200
        
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"

    def test_login_invalid_credentials(self, client):
        """Test login with invalid credentials"""
        login_data = {
            "username": "invalid@example.com",
            "password": "wrongpassword"
        }
        
        response = client.post("/auth/token", data=login_data)
        assert response.status_code == 401

    def test_login_missing_credentials(self, client):
        """Test login with missing credentials"""
        response = client.post("/auth/token", data={})
        assert response.status_code == 422  # Validation error

    def test_get_current_user_with_token(self, client):
        """Test getting current user with valid token"""
        # First, register a user to ensure one exists
        user_data = {
            "username": "tokenuser",
            "email": "tokenuser@example.com",
            "password": "password123",
            "first_name": "Token",
            "last_name": "User",
            "pdpa_consent": True
        }
        client.post("/auth/register", json=user_data)

        # Then login to get token
        login_data = {
            "username": "tokenuser@example.com",
            "password": "password123"
        }
        
        login_response = client.post("/auth/token", data=login_data)
        assert login_response.status_code == 200
        token = login_response.json()["access_token"]
        
        # Use token to get current user
        headers = {"Authorization": f"Bearer {token}"}
        response = client.get("/auth/me", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == "tokenuser@example.com"
        assert "id" in data
        assert "full_name" in data

    def test_get_current_user_without_token(self, client):
        """Test getting current user without token"""
        response = client.get("/auth/me")
        assert response.status_code == 401

    def test_get_current_user_invalid_token(self, client):
        """Test getting current user with invalid token"""
        headers = {"Authorization": "Bearer invalid_token"}
        response = client.get("/auth/me", headers=headers)
        assert response.status_code == 401

    def test_password_validation(self, client):
        """Test password validation requirements"""
        user_data = {
            "email": "testuser@example.com",
            "password": "123",  # Too short
            "full_name": "Test User",
            "pdpa_consent": True
        }
        
        response = client.post("/auth/register", json=user_data)
        # Should fail validation (assuming password length requirements)
        assert response.status_code in [400, 422]

    def test_email_validation(self, client):
        """Test email validation"""
        user_data = {
            "email": "invalid-email",  # Invalid email format
            "password": "validpassword123",
            "full_name": "Test User",
            "pdpa_consent": True
        }
        
        response = client.post("/auth/register", json=user_data)
        assert response.status_code == 422  # Validation error