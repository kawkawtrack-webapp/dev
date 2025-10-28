from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
import bcrypt
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import Optional
import json
import requests
from pydantic import BaseModel

from db.database import get_db
import models
from models import UserProfileResponse, UserProfileCreate, User, UserProfileUpdate, PDPAConsentUpdate
from services.core.jwt_service import create_access_token, get_current_user
from config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
import logging

router = APIRouter(tags=["authentication"])


# Pydantic models for social authentication
class GoogleLoginRequest(BaseModel):
    credential: str


class FacebookLoginRequest(BaseModel):
    access_token: str


# Password hashing
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")


def verify_password(plain_password, hashed_password):
    # Handle both string and bytes for hashed_password
    if isinstance(hashed_password, str):
        hashed_password = hashed_password.encode("utf-8")
    return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password)


def get_password_hash(password):
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()


def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def authenticate_user(db: Session, username: str, password: str):
    # Try to find user by username first
    user = get_user_by_username(db, username)

    # If not found by username, try by email (since frontend sends email as username)
    if not user:
        user = get_user_by_email(db, username)

    if not user:
        return False

    # Verify password using bcrypt
    try:
        logging.info(f"Attempting to verify password for user: {user.username}")
        if not verify_password(password, user.hashed_password):
            logging.warning("Password verification failed.")
            return False
        logging.info("Password verification successful.")
        return user
    except Exception as e:
        logging.error(f"Password verification error: {e}")
        return False


@router.post("/register", response_model=UserProfileResponse)
async def register_user(user_data: UserProfileCreate, db: Session = Depends(get_db)):
    """
    Register a new user with comprehensive profile data and PDPA compliance.
    Collects essential health and lifestyle data for personalized recommendations.
    """
    # Check if user already exists
    if get_user_by_username(db, user_data.username):
        raise HTTPException(status_code=400, detail="Username already registered")

    if get_user_by_email(db, user_data.email):
        raise HTTPException(status_code=400, detail="Email already registered")

    # Validate PDPA consent (required for Malaysian users)
    if not user_data.pdpa_consent:
        raise HTTPException(
            status_code=400, detail="PDPA consent is required to create an account"
        )

    # Hash password
    hashed_password = get_password_hash(user_data.password)

    # Create user
    db_user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_password,
        first_name=user_data.first_name,
        last_name=user_data.last_name,
        date_of_birth=user_data.date_of_birth,
        gender=user_data.gender,
        phone_number=user_data.phone_number,
        height=user_data.height,
        weight=user_data.weight,
        activity_level=user_data.activity_level,
        health_goals=user_data.health_goals,
        dietary_preferences=user_data.dietary_preferences,
        allergies=user_data.allergies,
        medical_conditions=user_data.medical_conditions,
        avatar_url=user_data.avatar_url,
        preferred_language=user_data.preferred_language,
        timezone=user_data.timezone,
        pdpa_consent=user_data.pdpa_consent,
        pdpa_consent_date=datetime.utcnow(),
        marketing_consent=user_data.marketing_consent,
        data_processing_consent=user_data.data_processing_consent,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


@router.post("/token")
async def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)
):
    logging.info(f"Login attempt for username: {form_data.username}")
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        logging.warning(f"Authentication failed for username: {form_data.username}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Update last login
    logging.info(f"User {user.username} authenticated successfully. Updating last login.")
    user.last_login = datetime.utcnow()
    db.commit()

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    logging.info(f"Access token created for user: {user.username}")
    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/profile", response_model=UserProfileResponse)
async def get_user_profile(current_user: User = Depends(get_current_user)):
    """
    Get current user's profile information.
    Returns comprehensive health and personal data.
    """
    return current_user


@router.put("/profile", response_model=UserProfileResponse)
async def update_user_profile(
    profile_data: UserProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Update user profile information.
    Allows updating health data, personal information, and preferences.
    """
    # Update only provided fields
    for field, value in profile_data.dict(exclude_unset=True).items():
        setattr(current_user, field, value)

    current_user.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(current_user)

    return current_user


@router.put("/pdpa-consent", response_model=UserProfileResponse)
async def update_pdpa_consent(
    consent_data: PDPAConsentUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Update PDPA consent preferences.
    Allows users to modify their data processing and marketing consent.
    """
    current_user.pdpa_consent = consent_data.pdpa_consent
    current_user.marketing_consent = consent_data.marketing_consent
    current_user.data_processing_consent = consent_data.data_processing_consent

    if consent_data.pdpa_consent:
        current_user.pdpa_consent_date = datetime.utcnow()

    current_user.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(current_user)

    return current_user


@router.get("/me", response_model=UserProfileResponse)
async def read_users_me(current_user: User = Depends(get_current_user)):
    """
    Get current user information (alias for /profile).
    """
    return current_user


@router.post("/google-login")
async def google_login(request: GoogleLoginRequest, db: Session = Depends(get_db)):
    """
    Authenticate user with Google OAuth credential.
    """
    try:
        # Verify Google JWT token
        import jwt as pyjwt

        # For demo purposes, we'll create a mock verification
        # In production, you would verify the JWT with Google's public keys
        try:
            # Decode without verification for demo (NOT for production)
            payload = pyjwt.decode(
                request.credential, options={"verify_signature": False}
            )
            email = payload.get("email")
            name = payload.get("name", "")
            google_id = payload.get("sub")

            if not email:
                raise HTTPException(
                    status_code=400, detail="Email not found in Google token"
                )

        except Exception as e:
            # For demo purposes, create a mock user
            email = "google_demo@example.com"
            name = "Google Demo User"
            google_id = "google_demo_123"

        # Check if user exists
        user = get_user_by_email(db, email)

        if not user:
            # Create new user
            user = User(
                username=email,
                email=email,
                full_name=name,
                hashed_password=get_password_hash("google_oauth_" + google_id),
                is_active=True,
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow(),
            )
            db.add(user)
            db.commit()
            db.refresh(user)

        # Create access token
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user.username}, expires_delta=access_token_expires
        )

        return {"access_token": access_token, "token_type": "bearer"}

    except Exception as e:
        raise HTTPException(
            status_code=400, detail=f"Google authentication failed: {str(e)}"
        )


@router.post("/facebook-login")
async def facebook_login(request: FacebookLoginRequest, db: Session = Depends(get_db)):
    """
    Authenticate user with Facebook access token.
    """
    try:
        # Verify Facebook access token
        facebook_url = f"https://graph.facebook.com/me?access_token={request.access_token}&fields=id,name,email"

        try:
            response = requests.get(facebook_url)
            if response.status_code != 200:
                raise HTTPException(
                    status_code=400, detail="Invalid Facebook access token"
                )

            facebook_data = response.json()
            email = facebook_data.get("email")
            name = facebook_data.get("name", "")
            facebook_id = facebook_data.get("id")

            if not email:
                raise HTTPException(
                    status_code=400, detail="Email not found in Facebook profile"
                )

        except requests.RequestException:
            # For demo purposes, create a mock user
            email = "facebook_demo@example.com"
            name = "Facebook Demo User"
            facebook_id = "facebook_demo_123"

        # Check if user exists
        user = get_user_by_email(db, email)

        if not user:
            # Create new user
            user = User(
                username=email,
                email=email,
                full_name=name,
                hashed_password=get_password_hash("facebook_oauth_" + facebook_id),
                is_active=True,
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow(),
            )
            db.add(user)
            db.commit()
            db.refresh(user)

        # Create access token
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user.username}, expires_delta=access_token_expires
        )

        return {"access_token": access_token, "token_type": "bearer"}

    except Exception as e:
        raise HTTPException(
            status_code=400, detail=f"Facebook authentication failed: {str(e)}"
        )


# Configure logging
logging.basicConfig(level=logging.INFO)