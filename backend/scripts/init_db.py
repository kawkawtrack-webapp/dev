#!/usr/bin/env python3
"""
Database initialization script
Run this to create all database tables
"""

import sys
import os

# Add the parent directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db.database import engine, Base
from models import (
    User, Badge, UserBadge, MealImage, UserHealthMetric, 
    NutritionGoal, DailyNutritionSummary, MoodTracking, 
    WaterIntake, ExerciseLog, SleepTracking
)

def init_database():
    """Create all database tables"""
    print("Creating database tables...")
    
    try:
        # Create all tables
        Base.metadata.create_all(bind=engine)
        print("✅ Database tables created successfully!")
        
        # Print created tables
        print("\nCreated tables:")
        for table_name in Base.metadata.tables.keys():
            print(f"  - {table_name}")
            
    except Exception as e:
        print(f"❌ Error creating database tables: {e}")
        return False
    
    return True

if __name__ == "__main__":
    init_database()