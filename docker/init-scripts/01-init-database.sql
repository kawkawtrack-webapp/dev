-- KKT Database Initialization Script
-- This script runs automatically when the PostgreSQL container starts for the first time

-- Ensure we're connected to the correct database
\c kktweb_app;

-- Grant additional privileges to the user
GRANT ALL ON SCHEMA public TO kkt_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO kkt_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO kkt_user;
GRANT ALL PRIVILEGES ON ALL FUNCTIONS IN SCHEMA public TO kkt_user;

-- Create extensions if needed
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Create basic tables structure (these will be managed by your application's ORM/migrations)
-- This is just to ensure the database is properly set up

-- Users table (if not managed by your auth system)
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(255) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Meals table
CREATE TABLE IF NOT EXISTS meals (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    meal_name VARCHAR(255),
    meal_type VARCHAR(50), -- breakfast, lunch, dinner, snack
    total_calories DECIMAL(10,2),
    total_protein DECIMAL(10,2),
    total_carbs DECIMAL(10,2),
    total_fat DECIMAL(10,2),
    total_fiber DECIMAL(10,2),
    total_sugar DECIMAL(10,2),
    total_sodium DECIMAL(10,2),
    scan_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Food items table
CREATE TABLE IF NOT EXISTS food_items (
    id SERIAL PRIMARY KEY,
    meal_id INTEGER REFERENCES meals(id) ON DELETE CASCADE,
    food_name VARCHAR(255) NOT NULL,
    quantity DECIMAL(10,2),
    unit VARCHAR(50),
    calories_per_unit DECIMAL(10,2),
    protein_per_unit DECIMAL(10,2),
    carbs_per_unit DECIMAL(10,2),
    fat_per_unit DECIMAL(10,2),
    fiber_per_unit DECIMAL(10,2),
    sugar_per_unit DECIMAL(10,2),
    sodium_per_unit DECIMAL(10,2),
    confidence_score DECIMAL(5,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Meal images table
CREATE TABLE IF NOT EXISTS meal_images (
    id SERIAL PRIMARY KEY,
    meal_id INTEGER REFERENCES meals(id) ON DELETE CASCADE,
    image_path VARCHAR(500) NOT NULL,
    image_size INTEGER,
    image_type VARCHAR(50),
    upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Nutrition goals table (for user preferences)
CREATE TABLE IF NOT EXISTS nutrition_goals (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    daily_calories INTEGER,
    daily_protein DECIMAL(10,2),
    daily_carbs DECIMAL(10,2),
    daily_fat DECIMAL(10,2),
    daily_fiber DECIMAL(10,2),
    daily_sodium DECIMAL(10,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for better performance
CREATE INDEX IF NOT EXISTS idx_meals_user_id ON meals(user_id);
CREATE INDEX IF NOT EXISTS idx_meals_scan_date ON meals(scan_date);
CREATE INDEX IF NOT EXISTS idx_food_items_meal_id ON food_items(meal_id);
CREATE INDEX IF NOT EXISTS idx_meal_images_meal_id ON meal_images(meal_id);
CREATE INDEX IF NOT EXISTS idx_nutrition_goals_user_id ON nutrition_goals(user_id);

-- Grant permissions on the new tables
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO kkt_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO kkt_user;

-- Create a function to update the updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Create triggers for updated_at columns
CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_meals_updated_at BEFORE UPDATE ON meals
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_nutrition_goals_updated_at BEFORE UPDATE ON nutrition_goals
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Insert some sample data (optional)
-- INSERT INTO users (username, email, password_hash) VALUES 
-- ('demo_user', 'demo@kkt.com', '$2b$12$example_hash_here')
-- ON CONFLICT (email) DO NOTHING;

COMMIT;