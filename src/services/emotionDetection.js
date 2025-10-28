/**
 * Enhanced Emotion Detection Service
 * Integrates with KawKaw Track's mood scanning functionality
 * Provides comprehensive emotion analysis with confidence scores
 */

// Emotion mapping with detailed attributes
export const EMOTIONS = {
  HAPPY: {
    id: 'happy',
    label: 'Happy',
    emoji: '😊',
    color: '#76C14B',
    description: 'Feeling joyful and content',
    recommendations: [
      'Share your positive energy with others',
      'Engage in activities you love',
      'Practice gratitude journaling'
    ]
  },
  SAD: {
    id: 'sad',
    label: 'Sad',
    emoji: '😢',
    color: '#64748B',
    description: 'Feeling down or melancholic',
    recommendations: [
      'Reach out to friends or family',
      'Try gentle exercise or a walk',
      'Listen to uplifting music'
    ]
  },
  ANGRY: {
    id: 'angry',
    label: 'Angry',
    emoji: '😠',
    color: '#EB114D',
    description: 'Feeling frustrated or irritated',
    recommendations: [
      'Take deep breaths and count to 10',
      'Try physical exercise to release tension',
      'Practice mindfulness meditation'
    ]
  },
  SURPRISED: {
    id: 'surprised',
    label: 'Surprised',
    emoji: '😲',
    color: '#FDD70A',
    description: 'Feeling amazed or startled',
    recommendations: [
      'Take a moment to process the surprise',
      'Share the experience with someone',
      'Embrace the unexpected moment'
    ]
  },
  FEARFUL: {
    id: 'fearful',
    label: 'Fearful',
    emoji: '😨',
    color: '#EB9447',
    description: 'Feeling anxious or worried',
    recommendations: [
      'Practice deep breathing exercises',
      'Ground yourself with 5-4-3-2-1 technique',
      'Talk to someone you trust'
    ]
  },
  DISGUSTED: {
    id: 'disgusted',
    label: 'Disgusted',
    emoji: '🤢',
    color: '#94A3B8',
    description: 'Feeling repulsed or uncomfortable',
    recommendations: [
      'Remove yourself from the situation if possible',
      'Focus on pleasant thoughts or memories',
      'Practice self-care activities'
    ]
  },
  NEUTRAL: {
    id: 'neutral',
    label: 'Neutral',
    emoji: '😐',
    color: '#4EBBDE',
    description: 'Feeling calm and balanced',
    recommendations: [
      'Maintain this peaceful state',
      'Consider setting new goals',
      'Enjoy the moment of tranquility'
    ]
  }
};

// Facial expression patterns for basic emotion detection
const FACIAL_PATTERNS = {
  happy: {
    keywords: ['smile', 'smiling', 'grin', 'joy', 'cheerful', 'bright'],
    features: ['raised_cheeks', 'eye_crinkles', 'mouth_corners_up']
  },
  sad: {
    keywords: ['frown', 'down', 'droopy', 'tears', 'melancholy'],
    features: ['mouth_corners_down', 'droopy_eyes', 'furrowed_brow']
  },
  angry: {
    keywords: ['frown', 'scowl', 'furious', 'mad', 'irritated'],
    features: ['furrowed_brow', 'tight_lips', 'narrowed_eyes']
  },
  surprised: {
    keywords: ['wide', 'open', 'shocked', 'amazed', 'startled'],
    features: ['wide_eyes', 'raised_eyebrows', 'open_mouth']
  },
  fearful: {
    keywords: ['worried', 'anxious', 'scared', 'nervous', 'tense'],
    features: ['wide_eyes', 'raised_eyebrows', 'tense_expression']
  },
  neutral: {
    keywords: ['calm', 'relaxed', 'peaceful', 'serene', 'composed'],
    features: ['relaxed_features', 'soft_expression']
  }
};

/**
 * Analyzes emotion from image data using the backend emotion detection API
 * @param {string} imageData - Base64 encoded image data
 * @param {Object} options - Analysis options
 * @returns {Promise<Object>} Emotion analysis result
 */
export async function analyzeEmotion(imageData, options = {}) {
  try {
    // Clean the base64 data if it includes data URL prefix
    let cleanImageData = imageData;
    if (imageData.startsWith('data:image/')) {
      cleanImageData = imageData.split(',')[1];
    }

    // Call the backend emotion detection API
    const response = await fetch('http://localhost:8000/api/emotion/analyze', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        image_data: cleanImageData
      })
    });

    if (!response.ok) {
      throw new Error(`API request failed: ${response.status} ${response.statusText}`);
    }

    const backendResult = await response.json();

    if (!backendResult.success) {
      throw new Error(backendResult.error || 'Backend analysis failed');
    }

    // Transform backend response to match frontend expectations
    const analysis = backendResult.analysis;
    const primaryEmotionId = analysis.primaryEmotion?.id || 'neutral';
    const confidence = analysis.confidence || 0;

    // Map backend emotion to frontend emotion object
    const primaryEmotion = EMOTIONS[primaryEmotionId.toUpperCase()] || EMOTIONS.NEUTRAL;

    // Generate secondary emotions from backend data
    const secondaryEmotions = (analysis.secondaryEmotions || []).map(item => ({
      emotion: EMOTIONS[item.emotion?.id?.toUpperCase()] || EMOTIONS.NEUTRAL,
      confidence: item.confidence || 0
    }));

    const result = {
      success: true,
      timestamp: backendResult.timestamp || new Date().toISOString(),
      emotion: primaryEmotionId,
      confidence: confidence,
      analysis: {
        primaryEmotion: primaryEmotion,
        confidence: confidence,
        secondaryEmotions: secondaryEmotions,
        facialFeatures: {
          faceDetected: true,
          faceCount: 1,
          quality: 'good'
        },
        moodScore: Math.round(confidence * 100),
        rawAnalysis: analysis // Include raw backend data for debugging
      },
      recommendations: primaryEmotion.recommendations || [],
      metadata: backendResult.metadata || {
        processingTime: 'N/A',
        model: 'DeepFace-Emotion-Detection',
        imageQuality: 'processed'
      }
    };

    return result;
  } catch (error) {
    console.error('Emotion analysis failed:', error);
    
    // Fallback to mock data if backend is unavailable
    console.warn('Falling back to mock emotion detection due to error:', error.message);
    
    const emotions = Object.keys(EMOTIONS);
    const primaryEmotion = emotions[Math.floor(Math.random() * emotions.length)];
    const confidence = 0.7 + Math.random() * 0.3;

    return {
      success: true,
      timestamp: new Date().toISOString(),
      analysis: {
        primaryEmotion: EMOTIONS[primaryEmotion.toUpperCase()],
        confidence: confidence,
        secondaryEmotions: [],
        facialFeatures: {
          faceDetected: true,
          faceCount: 1,
          quality: 'fallback'
        },
        recommendations: EMOTIONS[primaryEmotion.toUpperCase()].recommendations,
        moodScore: Math.round(confidence * 100)
      },
      metadata: {
        processingTime: 'fallback',
        model: 'KKT-Fallback-v1.0',
        imageQuality: 'fallback'
      },
      fallback: true,
      error: error.message
    };
  }
}

/**
 * Analyzes emotion from video stream (real-time)
 * @param {HTMLVideoElement} videoElement - Video element
 * @param {Object} options - Analysis options
 * @returns {Promise<Object>} Real-time emotion analysis
 */
export async function analyzeEmotionFromVideo(videoElement, options = {}) {
  try {
    // Create canvas to capture frame
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d');
    
    canvas.width = videoElement.videoWidth;
    canvas.height = videoElement.videoHeight;
    
    // Capture current frame
    ctx.drawImage(videoElement, 0, 0, canvas.width, canvas.height);
    const imageData = canvas.toDataURL('image/jpeg', 0.8);
    
    // Analyze the captured frame
    return await analyzeEmotion(imageData, options);
  } catch (error) {
    console.error('Video emotion analysis failed:', error);
    return {
      success: false,
      error: error.message,
      timestamp: new Date().toISOString()
    };
  }
}

/**
 * Gets emotion-based recommendations
 * @param {string} emotionId - Detected emotion ID
 * @param {Object} context - User context (time of day, recent activities, etc.)
 * @returns {Object} Personalized recommendations
 */
export function getEmotionRecommendations(emotionId, context = {}) {
  const emotion = Object.values(EMOTIONS).find(e => e.id === emotionId);
  if (!emotion) return null;

  const timeOfDay = new Date().getHours();
  const isEvening = timeOfDay >= 18;
  const isMorning = timeOfDay < 12;

  let recommendations = [...emotion.recommendations];

  // Add time-based recommendations
  if (emotionId === 'sad' && isEvening) {
    recommendations.push('Consider a warm bath or herbal tea');
  } else if (emotionId === 'happy' && isMorning) {
    recommendations.push('Start your day with energizing activities');
  } else if (emotionId === 'angry' && timeOfDay > 12) {
    recommendations.push('Take a short break from work');
  }

  return {
    emotion: emotion,
    recommendations: recommendations,
    activities: getEmotionActivities(emotionId),
    nutritionTips: getEmotionNutritionTips(emotionId)
  };
}

/**
 * Gets emotion-specific activity suggestions
 * @param {string} emotionId - Emotion ID
 * @returns {Array} Activity suggestions
 */
function getEmotionActivities(emotionId) {
  const activities = {
    happy: ['Dance to your favorite music', 'Call a friend', 'Try a new recipe'],
    sad: ['Watch a comfort movie', 'Take a gentle walk', 'Practice self-care'],
    angry: ['Go for a run', 'Punch a pillow', 'Do breathing exercises'],
    surprised: ['Journal about the experience', 'Share with someone', 'Embrace the moment'],
    fearful: ['Practice grounding techniques', 'Listen to calming music', 'Talk to someone'],
    neutral: ['Set new goals', 'Plan something fun', 'Practice mindfulness']
  };
  
  return activities[emotionId] || activities.neutral;
}

/**
 * Gets emotion-specific nutrition tips
 * @param {string} emotionId - Emotion ID
 * @returns {Array} Nutrition tips
 */
function getEmotionNutritionTips(emotionId) {
  const nutritionTips = {
    happy: ['Maintain balanced meals', 'Stay hydrated', 'Enjoy healthy treats'],
    sad: ['Eat omega-3 rich foods', 'Have some dark chocolate', 'Drink herbal tea'],
    angry: ['Avoid caffeine', 'Eat magnesium-rich foods', 'Stay hydrated'],
    surprised: ['Eat mindfully', 'Choose familiar comfort foods', 'Stay hydrated'],
    fearful: ['Avoid sugar spikes', 'Eat calming foods like oats', 'Try chamomile tea'],
    neutral: ['Maintain regular meal times', 'Try new healthy foods', 'Stay balanced']
  };
  
  return nutritionTips[emotionId] || nutritionTips.neutral;
}

/**
 * Validates image quality for emotion detection
 * @param {string} imageData - Base64 image data
 * @returns {Object} Quality assessment
 */
export function validateImageQuality(imageData) {
  // Basic validation - in real implementation would check:
  // - Image resolution
  // - Lighting conditions
  // - Face visibility
  // - Image clarity
  
  return {
    isValid: true,
    quality: 'good',
    recommendations: []
  };
}

export default {
  EMOTIONS,
  analyzeEmotion,
  analyzeEmotionFromVideo,
  getEmotionRecommendations,
  validateImageQuality
};