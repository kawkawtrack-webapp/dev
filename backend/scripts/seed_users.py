import os
import sys
from datetime import datetime, timezone
import json

# Add project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from backend.db.database import get_db
from backend.models import User
from backend.routers.auth import get_password_hash

def seed_users():
    """
    Seeds the database with initial user data.
    """
    users_data = [
        {
            "username": "james_kumar",
            "email": "james.kumar@example.com",
            "password": "securepassword123",
            "first_name": "James",
            "last_name": "Kumar",
            "date_of_birth": datetime(1990, 5, 15),
            "gender": "male",
            "phone_number": "123-456-7890",
            "height": 175,
            "weight": 70,
            "activity_level": "moderately_active",
            "health_goals": "muscle_gain",
            "dietary_preferences": "non_vegetarian",
            "allergies": json.dumps([]),
            "medical_conditions": json.dumps([]),
            "avatar_url": "https://example.com/avatar1.jpg",
            "preferred_language": "en",
            "timezone": "UTC",
            "pdpa_consent": True,
            "pdpa_consent_date": datetime.now(timezone.utc),
            "marketing_consent": True,
            "data_processing_consent": True,
            "is_active": True,
            "is_verified": True,
        },
        {
            "username": "jane_doe",
            "email": "jane.d@example.com",
            "password": "password456",
            "first_name": "Jane",
            "last_name": "Doe",
            "date_of_birth": datetime(1985, 8, 22),
            "gender": "female",
            "phone_number": "987-654-3210",
            "height": 165,
            "weight": 60,
            "activity_level": "lightly_active",
            "health_goals": "weight_loss",
            "dietary_preferences": "vegetarian",
            "allergies": json.dumps([]),
            "medical_conditions": json.dumps(["migraines"]),
            "avatar_url": "https://example.com/avatar2.jpg",
            "preferred_language": "en",
            "timezone": "UTC",
            "pdpa_consent": True,
            "pdpa_consent_date": datetime.now(timezone.utc),
            "marketing_consent": False,
            "data_processing_consent": True,
            "is_active": True,
            "is_verified": True,
        }
    ]

    db_generator = get_db()
    db = next(db_generator)
    try:
        for user_data in users_data:
            existing_user = db.query(User).filter(User.username == user_data["username"]).first()
            if existing_user:
                print(f"User {user_data['username']} already exists. Skipping.")
                continue
            
            hashed_password = get_password_hash(user_data["password"])
            user = User(
                username=user_data["username"],
                email=user_data["email"],
                hashed_password=hashed_password,
                first_name=user_data["first_name"],
                last_name=user_data["last_name"],
                date_of_birth=user_data["date_of_birth"],
                gender=user_data["gender"],
                phone_number=user_data["phone_number"],
                height=user_data["height"],
                weight=user_data["weight"],
                activity_level=user_data["activity_level"],
                health_goals=user_data["health_goals"],
                dietary_preferences=user_data["dietary_preferences"],
                allergies=user_data["allergies"],
                medical_conditions=user_data["medical_conditions"],
                avatar_url=user_data["avatar_url"],
                preferred_language=user_data["preferred_language"],
                timezone=user_data["timezone"],
                pdpa_consent=user_data["pdpa_consent"],
                pdpa_consent_date=user_data["pdpa_consent_date"],
                marketing_consent=user_data["marketing_consent"],
                data_processing_consent=user_data["data_processing_consent"],
                is_active=user_data["is_active"],
                is_verified=user_data["is_verified"],
            )
            db.add(user)
        db.commit()
        print("Successfully seeded users.")
    finally:
        db.close()

if __name__ == "__main__":
    seed_users()