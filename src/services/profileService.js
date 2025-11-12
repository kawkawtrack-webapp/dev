import api from './api';

/**
 * Update user's avatar URL
 * @param {string} avatarUrl - The URL of the user's avatar
 * @returns {Promise} - Response with updated avatar URL
 */
export const updateAvatar = async (avatarUrl) => {
  try {
    const response = await api.put('/auth/avatar', null, { params: { avatar_url: avatarUrl } });
    return response.data;
  } catch (error) {
    console.error('Error updating avatar:', error);
    throw error;
  }
};

/**
 * Upload avatar file
 * @param {File} file - The avatar file to upload
 * @returns {Promise} - Response with uploaded avatar URL
 */
export const uploadAvatar = async (file) => {
  try {
    const formData = new FormData();
    formData.append('avatar', file);
    
    const response = await api.post('/auth/upload-avatar', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    
    return response.data;
  } catch (error) {
    console.error('Error uploading avatar:', error);
    throw error;
  }
};

/**
 * Update user profile with BMI calculation
 * @param {Object} profileData - Profile data including height, weight, etc.
 * @returns {Promise} - Response with updated profile
 */
export const updateProfile = async (profileData) => {
  try {
    // Calculate BMI if height and weight are provided
    if (profileData.height && profileData.weight) {
      const heightInMeters = profileData.height / 100;
      const bmi = profileData.weight / (heightInMeters * heightInMeters);
      profileData.bmi = parseFloat(bmi.toFixed(1));
    }
    
    let response;
    
    // Try different methods and endpoints
    try {
      response = await api.put('/auth/profile', profileData);
    } catch {
      console.log('PUT method failed, trying PATCH...');
      try {
        response = await api.patch('/auth/profile', profileData);
      } catch {
        console.log('PATCH method failed, trying POST to /api/user/profile...');
        response = await api.post('/user/profile', profileData);
      }
    }
    
    return response.data;
  } catch (error) {
    console.error('Error updating profile:', error);
    throw error;
  }
};

/**
 * Get current user profile
 * @returns {Promise} - User profile data
 */
export const getUserProfile = async () => {
  try {
    const response = await api.get('/auth/profile');
    return response.data;
  } catch (error) {
    console.error('Error fetching user profile:', error);
    throw error;
  }
};

/**
 * Calculate BMI from height and weight
 * @param {number} height - Height in cm
 * @param {number} weight - Weight in kg
 * @returns {number} - Calculated BMI
 */
export const calculateBMI = (height, weight) => {
  if (!height || !weight) return null;
  const heightInMeters = height / 100;
  const bmi = weight / (heightInMeters * heightInMeters);
  return parseFloat(bmi.toFixed(1));
};

/**
 * Get BMI category based on BMI value
 * @param {number} bmi - BMI value
 * @returns {string} - BMI category
 */
export const getBMICategory = (bmi) => {
  if (!bmi) return 'Unknown';
  if (bmi < 18.5) return 'Underweight';
  if (bmi < 25) return 'Normal weight';
  if (bmi < 30) return 'Overweight';
  return 'Obese';
};

export default {
  updateAvatar,
  uploadAvatar,
  updateProfile,
  getUserProfile,
  calculateBMI,
  getBMICategory
};
