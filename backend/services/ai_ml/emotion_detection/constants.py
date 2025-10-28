"""
Emotion Detection Constants and Mappings
Contains all emotion-related constants, mappings, and recommendations
"""

# Updated emotion list based on the FER+ dataset
EMOTIONS = ['neutral', 'happiness', 'surprise', 'sadness', 'anger', 'disgust', 'fear', 'contempt']

# Canonical emotion mapping consistent with the trained model
EMOTION_MAPPINGS = {
    'happiness': {
        'emoji': '😊',
        'color': '#10B981',
        'label': 'Happy',
        'description': 'You appear to be in a positive, joyful mood',
        'category': 'positive'
    },
    'sadness': {
        'emoji': '😢',
        'color': '#6B7280',
        'label': 'Sad',
        'description': 'You seem to be feeling down or melancholic',
        'category': 'negative'
    },
    'neutral': {
        'emoji': '😐',
        'color': '#9CA3AF',
        'label': 'Neutral',
        'description': 'You appear calm and composed',
        'category': 'neutral'
    },
    'anger': {
        'emoji': '😠',
        'color': '#EF4444',
        'label': 'Angry',
        'description': 'You seem to be feeling frustrated or upset',
        'category': 'negative'
    },
    'surprise': {
        'emoji': '😲',
        'color': '#F59E0B',
        'label': 'Surprised',
        'description': 'You appear surprised or amazed',
        'category': 'neutral'
    },
    'fear': {
        'emoji': '😨',
        'color': '#8B5CF6',
        'label': 'Fearful',
        'description': 'You seem anxious or worried',
        'category': 'negative'
    },
    'disgust': {
        'emoji': '🤢',
        'color': '#84CC16',
        'label': 'Disgusted',
        'description': 'You appear to be feeling disgusted or repulsed',
        'category': 'negative'
    },
    'contempt': {
        'emoji': '😒',
        'color': '#71717A',
        'label': 'Contempt',
        'description': 'You appear to be feeling contemptuous or dismissive',
        'category': 'negative'
    }
}

# Model settings
MODEL_PATH = "emotion_model.h5"
MODEL_SETTINGS = {
    "img_size": 48
}

EMOTION_RECOMMENDATIONS = {
    'happiness': {
        'recommendations': [
            'Keep up the positive energy!',
            'Share your joy with others',
            'Consider journaling about what made you happy',
            'Engage in activities that maintain this mood'
        ],
        'activities': [
            'Listen to upbeat music',
            'Go for a walk in nature',
            'Call a friend or family member',
            'Practice gratitude meditation'
        ],
        'nutritionTips': [
            'Enjoy a balanced meal to sustain your energy',
            'Stay hydrated with plenty of water',
            'Consider foods rich in omega-3 fatty acids',
            'Treat yourself to something healthy you enjoy'
        ]
    },
    'sadness': {
        'recommendations': [
            'Allow yourself to feel these emotions',
            'Reach out to supportive friends or family',
            'Consider gentle self-care activities',
            'Practice mindfulness or meditation'
        ],
        'activities': [
            'Take a warm bath or shower',
            'Watch a comforting movie',
            'Do some light stretching or yoga',
            'Write in a journal about your feelings'
        ],
        'nutritionTips': [
            'Eat foods rich in vitamin D and B vitamins',
            'Consider dark chocolate in moderation',
            'Stay hydrated and avoid excessive caffeine',
            'Include omega-3 rich foods like salmon or walnuts'
        ]
    },
    'neutral': {
        'recommendations': [
            'This is a great time for reflection',
            'Consider setting new goals or intentions',
            'Engage in learning something new',
            'Practice mindfulness to stay present'
        ],
        'activities': [
            'Read a book or article',
            'Try a new hobby or skill',
            'Organize your living space',
            'Plan future activities you enjoy'
        ],
        'nutritionTips': [
            'Maintain a balanced diet with variety',
            'Stay consistent with meal timing',
            'Include plenty of fruits and vegetables',
            'Keep healthy snacks readily available'
        ]
    },
    'anger': {
        'recommendations': [
            'Take deep breaths to calm down',
            'Identify the source of your anger',
            'Consider physical exercise to release tension',
            'Practice anger management techniques'
        ],
        'activities': [
            'Go for a vigorous walk or run',
            'Try boxing or martial arts',
            'Do intense cardio exercise',
            'Practice progressive muscle relaxation'
        ],
        'nutritionTips': [
            'Avoid excessive caffeine and sugar',
            'Include magnesium-rich foods like spinach',
            'Stay well-hydrated',
            'Consider herbal teas like chamomile'
        ]
    },
    'surprise': {
        'recommendations': [
            'Embrace the unexpected moment',
            'Reflect on what surprised you',
            'Stay open to new experiences',
            'Share your surprise with others'
        ],
        'activities': [
            'Explore something new in your area',
            'Try a new restaurant or cuisine',
            'Take up a spontaneous activity',
            'Connect with someone unexpectedly'
        ],
        'nutritionTips': [
            'Try a new healthy recipe',
            'Experiment with exotic fruits or vegetables',
            'Stay balanced while being adventurous',
            'Keep energy levels stable with protein'
        ]
    },
    'fear': {
        'recommendations': [
            'Practice grounding techniques',
            'Focus on what you can control',
            'Seek support from trusted people',
            'Consider professional help if needed'
        ],
        'activities': [
            'Practice deep breathing exercises',
            'Try progressive muscle relaxation',
            'Engage in calming activities like reading',
            'Listen to soothing music'
        ],
        'nutritionTips': [
            'Limit caffeine and stimulants',
            'Include foods rich in magnesium and B vitamins',
            'Stay hydrated but avoid excessive fluids',
            'Consider herbal teas like lavender or passionflower'
        ]
    },
    'disgust': {
        'recommendations': [
            'Identify what triggered this feeling',
            'Remove yourself from the trigger if possible',
            'Practice cleansing or purifying activities',
            'Focus on things that bring you comfort'
        ],
        'activities': [
            'Take a refreshing shower',
            'Clean and organize your space',
            'Engage with pleasant scents or aromatherapy',
            'Spend time in fresh air outdoors'
        ],
        'nutritionTips': [
            'Focus on fresh, clean foods',
            'Include plenty of water and herbal teas',
            'Avoid foods that might upset your stomach',
            'Consider light, easily digestible meals'
        ]
    }
}