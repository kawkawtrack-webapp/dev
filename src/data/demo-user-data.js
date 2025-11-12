// Demo user data for showcasing the application features
export const demoUser = {
  id: 'demo-user-001',
  email: 'demo@kawkawtrack.com',
  name: 'Alex Turner',
  bio: 'Fitness enthusiast and healthy eating advocate. Love trying new recipes and staying active!',
  avatar_url: 'https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e?q=80&w=1887&auto=format&fit=crop&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D', // Default avatar URL
  joinDate: '2024-01-15',
  preferences: {
    dietaryRestrictions: ['vegetarian'],
    fitnessGoals: ['weight-loss', 'muscle-gain'],
    activityLevel: 'moderate',
    notifications: {
      mealReminders: true,
      workoutReminders: true,
      progressUpdates: true
    }
  },
  stats: {
    totalMeals: 156,
    streakDays: 23,
    badgesEarned: 8,
    pointsEarned: 2450
  }
};

export const demoMeals = [
  {
    id: 'meal-001',
    name: 'Quinoa Buddha Bowl',
    type: 'lunch',
    date: '2024-01-20',
    time: '12:30',
    calories: 485,
    protein: 18,
    carbs: 62,
    fat: 16,
    fiber: 12,
    ingredients: ['quinoa', 'chickpeas', 'avocado', 'spinach', 'cherry tomatoes', 'tahini'],
    image: '/api/placeholder/300/200',
    mood: 'energetic',
    satisfaction: 5
  },
  {
    id: 'meal-002',
    name: 'Greek Yogurt Parfait',
    type: 'breakfast',
    date: '2024-01-20',
    time: '08:15',
    calories: 320,
    protein: 20,
    carbs: 35,
    fat: 8,
    fiber: 6,
    ingredients: ['greek yogurt', 'blueberries', 'granola', 'honey', 'almonds'],
    image: '/api/placeholder/300/200',
    mood: 'satisfied',
    satisfaction: 4
  },
  {
    id: 'meal-003',
    name: 'Grilled Salmon with Vegetables',
    type: 'dinner',
    date: '2024-01-19',
    time: '19:00',
    calories: 420,
    protein: 35,
    carbs: 25,
    fat: 22,
    fiber: 8,
    ingredients: ['salmon', 'broccoli', 'sweet potato', 'olive oil', 'lemon'],
    image: '/api/placeholder/300/200',
    mood: 'content',
    satisfaction: 5
  }
];

export const demoActivities = [
  {
    id: 'activity-001',
    name: 'Morning Yoga',
    type: 'yoga',
    date: '2024-01-20',
    duration: 30,
    caloriesBurned: 120,
    intensity: 'low',
    mood: 'peaceful'
  },
  {
    id: 'activity-002',
    name: 'Evening Run',
    type: 'cardio',
    date: '2024-01-19',
    duration: 45,
    caloriesBurned: 380,
    intensity: 'high',
    mood: 'energetic'
  },
  {
    id: 'activity-003',
    name: 'Weight Training',
    type: 'strength',
    date: '2024-01-18',
    duration: 60,
    caloriesBurned: 250,
    intensity: 'high',
    mood: 'accomplished'
  }
];

export const demoBadges = [
  {
    id: 'badge-001',
    name: 'Healthy Streak',
    description: 'Logged meals for 7 consecutive days',
    icon: '🔥',
    earnedDate: '2024-01-18',
    category: 'consistency'
  },
  {
    id: 'badge-002',
    name: 'Veggie Lover',
    description: 'Ate 5 different vegetables in one day',
    icon: '🥬',
    earnedDate: '2024-01-15',
    category: 'nutrition'
  },
  {
    id: 'badge-003',
    name: 'Early Bird',
    description: 'Completed morning workout 5 times',
    icon: '🌅',
    earnedDate: '2024-01-12',
    category: 'fitness'
  },
  {
    id: 'badge-004',
    name: 'Hydration Hero',
    description: 'Drank 8 glasses of water daily for a week',
    icon: '💧',
    earnedDate: '2024-01-10',
    category: 'wellness'
  }
];

export const demoNutritionGoals = {
  daily: {
    calories: 2000,
    protein: 150,
    carbs: 250,
    fat: 65,
    fiber: 25,
    water: 8 // glasses
  },
  current: {
    calories: 1225,
    protein: 73,
    carbs: 122,
    fat: 46,
    fiber: 26,
    water: 6
  }
};

export const demoWeeklyProgress = [
  { day: 'Mon', calories: 1950, target: 2000 },
  { day: 'Tue', calories: 2100, target: 2000 },
  { day: 'Wed', calories: 1850, target: 2000 },
  { day: 'Thu', calories: 2050, target: 2000 },
  { day: 'Fri', calories: 1900, target: 2000 },
  { day: 'Sat', calories: 2200, target: 2000 },
  { day: 'Sun', calories: 1800, target: 2000 }
];

export const demoMoodData = [
  { date: '2024-01-15', mood: 'happy', energy: 8, stress: 3 },
  { date: '2024-01-16', mood: 'content', energy: 7, stress: 4 },
  { date: '2024-01-17', mood: 'energetic', energy: 9, stress: 2 },
  { date: '2024-01-18', mood: 'calm', energy: 6, stress: 3 },
  { date: '2024-01-19', mood: 'motivated', energy: 8, stress: 2 },
  { date: '2024-01-20', mood: 'satisfied', energy: 7, stress: 3 }
];

export const demoRecommendations = [
  {
    id: 'rec-001',
    type: 'meal',
    title: 'Try a Mediterranean Bowl',
    description: 'Based on your love for quinoa bowls, you might enjoy this Mediterranean-inspired version.',
    image: '/api/placeholder/200/150'
  },
  {
    id: 'rec-002',
    type: 'activity',
    title: 'Add Strength Training',
    description: 'Your cardio routine is great! Consider adding 2 strength sessions per week.',
    image: '/api/placeholder/200/150'
  },
  {
    id: 'rec-003',
    type: 'wellness',
    title: 'Meditation Challenge',
    description: 'Your stress levels are low - try a 10-day meditation challenge to maintain balance.',
    image: '/api/placeholder/200/150'
  }
];

export const demoAchievements = {
  thisWeek: {
    mealsLogged: 18,
    workoutsCompleted: 4,
    waterGoalsMet: 5,
    sleepGoalsMet: 6
  },
  thisMonth: {
    totalMeals: 78,
    totalWorkouts: 16,
    badgesEarned: 3,
    streakRecord: 23
  }
};