"""
Pytest configuration and fixtures for KawKaw Track backend testing
"""
import pytest
import asyncio
from playwright.async_api import async_playwright
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.main import app
from backend.db.database import get_db, Base

# Test database URL - Use PostgreSQL test database
SQLALCHEMY_DATABASE_URL = os.getenv("TEST_DATABASE_URL", "postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app_test")

engine = create_engine(SQLALCHEMY_DATABASE_URL)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@pytest.fixture(scope="session")
def setup_database():
    """Create test database tables."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client(setup_database):
    """Create a test client for the FastAPI app."""
    return TestClient(app)

@pytest.fixture
async def browser():
    """Create a browser instance for testing."""
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        yield browser
        await browser.close()

@pytest.fixture
async def page(browser):
    """Create a page instance for testing."""
    page = await browser.new_page()
    yield page
    await page.close()

@pytest.fixture
async def authenticated_page(page):
    """Create an authenticated page for testing protected routes."""
    # Navigate to login page
    await page.goto("http://localhost:3000")
    
    # Perform login
    await page.click('button:has-text("Login")')
    await page.fill('input[name="email"]', 'demo@kkt.com')
    await page.fill('input[name="password"]', 'demo123')
    await page.click('button[type="submit"]')
    
    # Wait for successful login
    await page.wait_for_url("**/dashboard")
    
    yield page

@pytest.fixture
def test_user_data():
    """Test user data for authentication tests."""
    return {
        "email": "test@example.com",
        "password": "testpassword123",
        "full_name": "Test User"
    }

@pytest.fixture
def test_meal_data():
    """Test meal data for meal tracking tests."""
    return {
        "name": "Test Meal",
        "calories": 500,
        "protein": 25.0,
        "carbs": 50.0,
        "fat": 15.0,
        "meal_type": "lunch"
    }

# Playwright specific fixtures
@pytest.fixture(scope="session")
def playwright():
    """Playwright instance for the session."""
    with async_playwright() as p:
        yield p

@pytest.fixture
async def context(browser):
    """Browser context for isolated testing."""
    context = await browser.new_context()
    yield context
    await context.close()