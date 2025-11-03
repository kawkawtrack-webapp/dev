-- Add New User and Mock Data

-- Insert new user
INSERT INTO users (username, email, password_hash, created_at) VALUES
('shaidan', 'shaidan@kkt.com', 'hashed_password_16', NOW());

-- Get the new user_id
-- (Assuming the new user_id is 16)

-- Insert nutrition goal for the new user
INSERT INTO nutrition_goals (user_id, daily_calories, daily_protein, daily_carbs, daily_fat, created_at) VALUES
(16, 2200, 160, 250, 75, NOW());

-- Insert meals for the new user
INSERT INTO meals (user_id, meal_name, meal_type, total_calories, total_protein, total_carbs, total_fat, scan_date) VALUES
(16, 'Breakfast Burrito', 'breakfast', 450, 30, 40, 20, NOW()),
(16, 'Chicken Caesar Salad', 'lunch', 500, 40, 20, 30, NOW()),
(16, 'Steak with Roasted Vegetables', 'dinner', 650, 50, 45, 30, NOW());

-- Get the new meal_ids
-- (Assuming the new meal_ids are 41, 42, 43)

-- Insert food items for the new meals
INSERT INTO food_items (meal_id, food_name, quantity, unit, calories_per_unit, protein_per_unit, carbs_per_unit, fat_per_unit, fiber_per_unit, sugar_per_unit, sodium_per_unit, confidence_score, created_at) VALUES
(41, 'Eggs', 2, 'large', 70, 6, 1, 5, 0, 1, 70, 95, NOW()),
(41, 'Tortilla', 1, 'large', 140, 4, 26, 3, 1, 1, 350, 88, NOW()),
(41, 'Sausage', 2, 'oz', 100, 5, 0, 9, 0, 0, 300, 92, NOW()),
(42, 'Grilled Chicken', 5, 'oz', 165, 31, 0, 3.6, 0, 0, 74, 95, NOW()),
(42, 'Romaine Lettuce', 2, 'cups', 15, 1, 3, 0.2, 2, 1, 10, 90, NOW()),
(42, 'Caesar Dressing', 2, 'tbsp', 160, 1, 1, 17, 0, 1, 340, 85, NOW()),
(43, 'Sirloin Steak', 6, 'oz', 340, 50, 0, 15, 0, 0, 100, 95, NOW()),
(43, 'Broccoli', 1, 'cup', 55, 3.7, 11, 0.6, 5, 2, 50, 90, NOW()),
(43, 'Potatoes', 1, 'medium', 163, 4.3, 37, 0.2, 4, 1, 10, 92, NOW());

-- Insert meal images for the new meals
INSERT INTO meal_images (meal_id, image_path, image_size, image_type, upload_date) VALUES
(41, '/images/meals/breakfast_burrito_001.jpg', 2100000, 'JPEG', NOW()),
(42, '/images/meals/chicken_caesar_salad_001.jpg', 2200000, 'JPEG', NOW()),
(43, '/images/meals/steak_vegetables_001.jpg', 2500000, 'JPEG', NOW());
