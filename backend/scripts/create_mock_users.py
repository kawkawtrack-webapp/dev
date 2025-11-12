#!/usr/bin/env python3
"""
Create Mock Users Script
Generates 10 realistic mock users for testing the KawKaw Track application
"""

import sys
from datetime import datetime, timedelta
import random
from db.database import SessionLocal, engine
from models import User, Base
from passlib.context import CryptContext

# Use the same password context as the auth service
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password):
    """Hash password using passlib (same as auth service)"""
    return pwd_context.hash(password)


def create_mock_users():
    """Create 10 mock users with realistic data"""

    # Create database session
    db = SessionLocal()

    # Mock user data
    mock_users_data = [
        {
            "username": "john_smith",
            "email": "john.smith@example.com",
            "password": "password123",
            "first_name": "John",
            "last_name": "Smith",
            "date_of_birth": datetime(1985, 3, 15),
            "gender": "male",
            "phone_number": "+60123456789",
            "height": 178.0,
            "weight": 82.5,
            "activity_level": "moderately_active",
            "health_goals": "weight_loss",
            "dietary_preferences": "balanced",
            "allergies": "none",
            "medical_conditions": "none",
        },
        {
            "username": "sarah_jones",
            "email": "sarah.jones@example.com",
            "password": "password123",
            "first_name": "Sarah",
            "last_name": "Jones",
            "date_of_birth": datetime(1992, 7, 22),
            "gender": "female",
            "phone_number": "+60198765432",
            "height": 165.0,
            "weight": 58.0,
            "activity_level": "very_active",
            "health_goals": "muscle_gain",
            "dietary_preferences": "vegetarian",
            "allergies": "none",
            "medical_conditions": "none",
        },
        {
            "username": "mike_chen",
            "email": "mike.chen@example.com",
            "password": "password123",
            "first_name": "Mike",
            "last_name": "Chen",
            "date_of_birth": datetime(1988, 11, 8),
            "gender": "male",
            "phone_number": "+60187654321",
            "height": 172.0,
            "weight": 75.0,
            "activity_level": "lightly_active",
            "health_goals": "maintain_weight",
            "dietary_preferences": "balanced",
            "allergies": "peanuts",
            "medical_conditions": "none",
        },
        {
            "username": "emily_tan",
            "email": "emily.tan@example.com",
            "password": "password123",
            "first_name": "Emily",
            "last_name": "Tan",
            "date_of_birth": datetime(1995, 4, 30),
            "gender": "female",
            "phone_number": "+60176543210",
            "height": 160.0,
            "weight": 52.0,
            "activity_level": "moderately_active",
            "health_goals": "improve_fitness",
            "dietary_preferences": "vegan",
            "allergies": "dairy",
            "medical_conditions": "none",
        },
        {
            "username": "david_lee",
            "email": "david.lee@example.com",
            "password": "password123",
            "first_name": "David",
            "last_name": "Lee",
            "date_of_birth": datetime(1990, 9, 12),
            "gender": "male",
            "phone_number": "+60165432109",
            "height": 180.0,
            "weight": 88.0,
            "activity_level": "very_active",
            "health_goals": "muscle_gain",
            "dietary_preferences": "keto",
            "allergies": "none",
            "medical_conditions": "none",
        },
        {
            "username": "lisa_wong",
            "email": "lisa.wong@example.com",
            "password": "password123",
            "first_name": "Lisa",
            "last_name": "Wong",
            "date_of_birth": datetime(1987, 6, 18),
            "gender": "female",
            "phone_number": "+60154321098",
            "height": 168.0,
            "weight": 65.0,
            "activity_level": "lightly_active",
            "health_goals": "weight_loss",
            "dietary_preferences": "mediterranean",
            "allergies": "shellfish",
            "medical_conditions": "high_blood_pressure",
        },
        {
            "username": "james_kumar",
            "email": "james.kumar@example.com",
            "password": "password123",
            "first_name": "James",
            "last_name": "Kumar",
            "date_of_birth": datetime(1993, 2, 25),
            "gender": "male",
            "phone_number": "+60143210987",
            "height": 175.0,
            "weight": 70.0,
            "activity_level": "sedentary",
            "health_goals": "improve_fitness",
            "dietary_preferences": "balanced",
            "allergies": "none",
            "medical_conditions": "diabetes_type2",
        },
        {
            "username": "amy_lim",
            "email": "amy.lim@example.com",
            "password": "password123",
            "first_name": "Amy",
            "last_name": "Lim",
            "date_of_birth": datetime(1991, 12, 5),
            "gender": "female",
            "phone_number": "+60132109876",
            "height": 162.0,
            "weight": 55.0,
            "activity_level": "moderately_active",
            "health_goals": "maintain_weight",
            "dietary_preferences": "paleo",
            "allergies": "gluten",
            "medical_conditions": "none",
        },
        {
            "username": "ryan_ng",
            "email": "ryan.ng@example.com",
            "password": "password123",
            "first_name": "Ryan",
            "last_name": "Ng",
            "date_of_birth": datetime(1989, 8, 20),
            "gender": "male",
            "phone_number": "+60121098765",
            "height": 176.0,
            "weight": 78.0,
            "activity_level": "very_active",
            "health_goals": "weight_loss",
            "dietary_preferences": "balanced",
            "allergies": "none",
            "medical_conditions": "none",
        },
        {
            "username": "jessica_tan",
            "email": "jessica.tan@example.com",
            "password": "password123",
            "first_name": "Jessica",
            "last_name": "Tan",
            "date_of_birth": datetime(1994, 5, 14),
            "gender": "female",
            "phone_number": "+60110987654",
            "height": 158.0,
            "weight": 50.0,
            "activity_level": "lightly_active",
            "health_goals": "muscle_gain",
            "dietary_preferences": "vegetarian",
            "allergies": "eggs",
            "medical_conditions": "none",
        },
    ]

    print("=" * 70)
    print("Creating Mock Users for KawKaw Track".center(70))
    print("=" * 70)
    print()

    created_count = 0
    skipped_count = 0

    for user_data in mock_users_data:
        try:
            # Check if user already exists
            existing_user = (
                db.query(User)
                .filter(
                    (User.username == user_data["username"])
                    | (User.email == user_data["email"])
                )
                .first()
            )

            if existing_user:
                print(f"⚠ Skipping {user_data['username']} - already exists")
                skipped_count += 1
                continue

            # Hash the password
            hashed_password = get_password_hash(user_data["password"])

            # Create user object
            new_user = User(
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
                avatar_url=f"https://ui-avatars.com/api/?name={user_data['first_name']}+{user_data['last_name']}&background=random",
                preferred_language="en",
                timezone="Asia/Kuala_Lumpur",
                pdpa_consent=True,
                pdpa_consent_date=datetime.utcnow(),
                marketing_consent=random.choice([True, False]),
                data_processing_consent=True,
                is_active=True,
                is_verified=True,
                created_at=datetime.utcnow() - timedelta(days=random.randint(1, 90)),
                updated_at=datetime.utcnow(),
                last_login=datetime.utcnow() - timedelta(hours=random.randint(1, 72)),
            )

            db.add(new_user)
            db.commit()
            db.refresh(new_user)

            print(f"✓ Created user: {user_data['username']} ({user_data['email']})")
            print(f"  - Name: {user_data['first_name']} {user_data['last_name']}")
            print(f"  - Goals: {user_data['health_goals']}")
            print(f"  - Diet: {user_data['dietary_preferences']}")
            print()

            created_count += 1

        except Exception as e:
            print(f"✗ Error creating {user_data['username']}: {str(e)}")
            db.rollback()
            continue

    db.close()

    print("=" * 70)
    print(f"Summary: {created_count} users created, {skipped_count} skipped")
    print("=" * 70)
    print()
    print("All mock users use password: password123")
    print()

    # Display all users
    if created_count > 0:
        print("\nVerifying users in database...")
        db = SessionLocal()
        all_users = db.query(User).all()
        print(f"\nTotal users in database: {len(all_users)}")
        print("\nUser List:")
        print("-" * 70)
        for i, user in enumerate(all_users, 1):
            print(
                f"{i}. {user.username:20} | {user.email:30} | {user.first_name} {user.last_name}"
            )
        print("-" * 70)
        db.close()

    return created_count


if __name__ == "__main__":
    try:
        # Ensure tables exist
        Base.metadata.create_all(bind=engine)
        print("Database tables verified.\n")

        # Create mock users
        count = create_mock_users()

        if count > 0:
            print("\n✓ Success! Mock users created successfully.")
            print("\nYou can now login with any of these users:")
            print("  Username: <any username above>")
            print("  Password: password123")
            print("\nTest the API at: http://localhost:8000/docs")
        else:
            print("\n⚠ No new users were created (they may already exist).")

        sys.exit(0)

    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        import traceback

        traceback.print_exc()
        sys.exit(1)
