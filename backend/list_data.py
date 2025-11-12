from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, User, MealImage, Badge, UserBadge

import argparse

# Create database engine
DATABASE_URL = "postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app"

parser = argparse.ArgumentParser()
parser.add_argument("--db-url", default=DATABASE_URL)
args = parser.parse_args()

engine = create_engine(args.db_url)

# Create session
Session = sessionmaker(bind=engine)
session = Session()

def print_users():
    print("\n=== Users ===")
    users = session.query(User).all()
    for user in users:
        print(f"ID: {user.id}")
        print(f"Username: {user.username}")
        print(f"Email: {user.email}")
        print(f"Name: {user.first_name} {user.last_name}")
        print("-" * 30)

def print_badges():
    print("\n=== Badges ===")
    badges = session.query(Badge).all()
    for badge in badges:
        print(f"ID: {badge.id}")
        print(f"Name: {badge.name}")
        print(f"Description: {badge.description}")
        print("-" * 30)

def print_meal_images():
    print("\n=== Meal Images ===")
    meals = session.query(MealImage).all()
    for meal in meals:
        print(f"ID: {meal.id}")
        print(f"User ID: {meal.user_id}")
        print(f"Meal Type: {meal.meal_type}")
        print(f"Image URL: {meal.image_url}")
        print("-" * 30)

if __name__ == "__main__":
    try:
        print_users()
        print_badges()
        print_meal_images()
    except Exception as e:
        print(f"Error: {e}")
    finally:
        session.close()