-- KKT Web App - Mock Data Population Script (15 Users)
-- This script clears existing data and populates the database with 15 users,
-- 15 nutrition goals, and 40 meals.

-- Clear existing data from tables in the correct order
TRUNCATE TABLE meal_images, food_items, meals, nutrition_goals, users RESTART IDENTITY CASCADE;

-- Insert 15 Mock Users
INSERT INTO users (username, email, password_hash, created_at) VALUES
('john_doe', 'john.doe@email.com', 'hashed_password_1', '2024-01-15 08:30:00'),
('sarah_smith', 'sarah.smith@gmail.com', 'hashed_password_2', '2024-01-16 09:15:00'),
('mike_johnson', 'mike.j@yahoo.com', 'hashed_password_3', '2024-01-17 10:45:00'),
('emily_davis', 'emily.d@outlook.com', 'hashed_password_4', '2024-01-18 11:20:00'),
('chris_wilson', 'chris.wilson@icloud.com', 'hashed_password_5', '2024-01-19 12:00:00'),
('jessica_brown', 'jess.brown@email.com', 'hashed_password_6', '2024-01-20 13:10:00'),
('david_miller', 'david.miller@gmail.com', 'hashed_password_7', '2024-01-21 14:30:00'),
('lisa_jones', 'lisa.jones@yahoo.com', 'hashed_password_8', '2024-01-22 15:05:00'),
('brian_anderson', 'brian.a@outlook.com', 'hashed_password_9', '2024-01-23 16:40:00'),
('nancy_thomas', 'nancy.thomas@icloud.com', 'hashed_password_10', '2024-01-24 17:15:00'),
('kevin_white', 'kevin.white@email.com', 'hashed_password_11', '2024-01-25 18:00:00'),
('sandra_lee', 'sandra.lee@gmail.com', 'hashed_password_12', '2024-01-26 19:25:00'),
('mark_harris', 'mark.harris@yahoo.com', 'hashed_password_13', '2024-01-27 20:00:00'),
('betty_clark', 'betty.clark@outlook.com', 'hashed_password_14', '2024-01-28 21:30:00'),
('paul_lewis', 'paul.lewis@icloud.com', 'hashed_password_15', '2024-01-29 22:05:00');

-- Insert 15 Mock Nutrition Goals (one for each user)
INSERT INTO nutrition_goals (user_id, daily_calories, daily_protein, daily_carbs, daily_fat, created_at) VALUES
(1, 2000, 150.00, 250.00, 67.00, '2024-01-15 08:30:00'),
(2, 1800, 120.00, 225.00, 60.00, '2024-01-16 09:15:00'),
(3, 2200, 165.00, 275.00, 73.00, '2024-01-17 10:45:00'),
(4, 1900, 140.00, 240.00, 63.00, '2024-01-18 11:20:00'),
(5, 2500, 180.00, 310.00, 83.00, '2024-01-19 12:00:00'),
(6, 1750, 130.00, 220.00, 58.00, '2024-01-20 13:10:00'),
(7, 2100, 155.00, 260.00, 70.00, '2024-01-21 14:30:00'),
(8, 1950, 145.00, 245.00, 65.00, '2024-01-22 15:05:00'),
(9, 2300, 170.00, 290.00, 77.00, '2024-01-23 16:40:00'),
(10, 1850, 135.00, 230.00, 62.00, '2024-01-24 17:15:00'),
(11, 2400, 175.00, 300.00, 80.00, '2024-01-25 18:00:00'),
(12, 1700, 125.00, 215.00, 57.00, '2024-01-26 19:25:00'),
(13, 2600, 190.00, 325.00, 87.00, '2024-01-27 20:00:00'),
(14, 1600, 115.00, 200.00, 53.00, '2024-01-28 21:30:00'),
(15, 2750, 200.00, 340.00, 92.00, '2024-01-29 22:05:00');

-- Insert 40 Mock Meals (distributed among users)
INSERT INTO meals (user_id, meal_name, meal_type, total_calories, total_protein, total_carbs, total_fat, scan_date) VALUES
(1, 'Grilled Chicken Salad', 'lunch', 450.00, 40.00, 20.00, 25.00, '2024-02-10 12:30:00'),
(2, 'Oatmeal with Berries', 'breakfast', 320.00, 10.00, 60.00, 5.00, '2024-02-10 08:15:00'),
(3, 'Salmon with Quinoa', 'dinner', 550.00, 45.00, 40.00, 25.00, '2024-02-10 19:00:00'),
(4, 'Greek Yogurt Parfait', 'snack', 250.00, 20.00, 30.00, 5.00, '2024-02-10 15:30:00'),
(5, 'Turkey Sandwich', 'lunch', 380.00, 30.00, 40.00, 12.00, '2024-02-10 13:00:00'),
(6, 'Scrambled Eggs & Toast', 'breakfast', 300.00, 20.00, 25.00, 15.00, '2024-02-11 07:45:00'),
(7, 'Beef Stir-fry', 'dinner', 480.00, 35.00, 45.00, 20.00, '2024-02-11 18:30:00'),
(8, 'Apple with Peanut Butter', 'snack', 200.00, 5.00, 25.00, 10.00, '2024-02-11 10:15:00'),
(9, 'Caesar Salad with Chicken', 'lunch', 420.00, 35.00, 15.00, 25.00, '2024-02-11 12:45:00'),
(10, 'Protein Smoothie', 'breakfast', 350.00, 30.00, 40.00, 8.00, '2024-02-11 08:00:00'),
(11, 'Pasta Primavera', 'dinner', 500.00, 15.00, 80.00, 12.00, '2024-02-11 19:15:00'),
(12, 'Handful of Almonds', 'snack', 180.00, 6.00, 8.00, 15.00, '2024-02-11 14:20:00'),
(13, 'Tuna Salad Wrap', 'lunch', 350.00, 25.00, 30.00, 15.00, '2024-02-12 12:00:00'),
(14, 'Pancakes with Syrup', 'breakfast', 450.00, 8.00, 90.00, 5.00, '2024-02-12 09:30:00'),
(15, 'Grilled Salmon', 'dinner', 400.00, 40.00, 5.00, 25.00, '2024-02-12 18:45:00'),
(1, 'Hummus with Veggies', 'snack', 220.00, 8.00, 20.00, 12.00, '2024-02-12 15:45:00'),
(2, 'Chicken Burrito Bowl', 'lunch', 550.00, 40.00, 50.00, 20.00, '2024-02-12 13:15:00'),
(3, 'Avocado Toast', 'breakfast', 280.00, 10.00, 30.00, 15.00, '2024-02-13 08:30:00'),
(4, 'Pork Chops with Rice', 'dinner', 520.00, 45.00, 40.00, 20.00, '2024-02-13 19:30:00'),
(5, 'Cheese and Crackers', 'snack', 300.00, 12.00, 25.00, 18.00, '2024-02-13 16:00:00'),
(6, 'Veggie Burger', 'lunch', 400.00, 20.00, 45.00, 15.00, '2024-02-13 12:30:00'),
(7, 'French Toast', 'breakfast', 380.00, 12.00, 60.00, 10.00, '2024-02-14 09:00:00'),
(8, 'Shrimp Scampi', 'dinner', 450.00, 30.00, 40.00, 20.00, '2024-02-14 18:15:00'),
(9, 'Protein Bar', 'snack', 250.00, 20.00, 25.00, 8.00, '2024-02-14 14:45:00'),
(10, 'Fish Tacos', 'lunch', 420.00, 30.00, 35.00, 20.00, '2024-02-14 13:30:00'),
(11, 'Chicken Noodle Soup', 'dinner', 320.00, 25.00, 30.00, 10.00, '2024-02-15 19:00:00'),
(12, 'Cereal with Milk', 'breakfast', 280.00, 8.00, 50.00, 4.00, '2024-02-15 07:30:00'),
(13, 'Mixed Nuts', 'snack', 200.00, 7.00, 8.00, 18.00, '2024-02-15 15:15:00'),
(14, 'Club Sandwich', 'lunch', 550.00, 40.00, 45.00, 25.00, '2024-02-15 12:15:00'),
(15, 'Lamb Curry', 'dinner', 580.00, 35.00, 50.00, 30.00, '2024-02-15 20:00:00'),
(1, 'Fruit Salad', 'breakfast', 150.00, 2.00, 35.00, 1.00, '2024-02-16 08:00:00'),
(2, 'Leftover Lamb Curry', 'lunch', 580.00, 35.00, 50.00, 30.00, '2024-02-16 12:30:00'),
(3, 'Cottage Cheese', 'snack', 120.00, 15.00, 5.00, 5.00, '2024-02-16 16:00:00'),
(4, 'Spaghetti Bolognese', 'dinner', 600.00, 30.00, 70.00, 22.00, '2024-02-16 19:45:00'),
(5, 'Waffles', 'breakfast', 400.00, 10.00, 70.00, 10.00, '2024-02-17 09:00:00'),
(6, 'Chicken Wrap', 'lunch', 420.00, 30.00, 35.00, 18.00, '2024-02-17 13:00:00'),
(7, 'Rice Cakes with Avocado', 'snack', 180.00, 4.00, 20.00, 10.00, '2024-02-17 16:30:00'),
(8, 'Steak and Potatoes', 'dinner', 700.00, 50.00, 50.00, 35.00, '2024-02-17 20:00:00'),
(9, 'Bagel with Cream Cheese', 'breakfast', 350.00, 12.00, 55.00, 10.00, '2024-02-18 08:45:00'),
(10, 'Cobb Salad', 'lunch', 550.00, 40.00, 15.00, 35.00, '2024-02-18 12:45:00');
