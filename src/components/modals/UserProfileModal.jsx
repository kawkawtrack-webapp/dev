import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { useAuth } from '../../contexts/AuthContext';
import { FaCheck, FaUserCircle, FaTimes, FaInfoCircle, FaSpinner } from 'react-icons/fa';

const UserProfileModal = ({ isOpen, onClose, onSave }) => {
  const { user, updateProfile, isDemoMode } = useAuth();
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    age: '',
    height: '',
    weight: '',
    activity_level: 'moderate',
    dietary_preferences: [],
    health_goals: [],
    avatar: ''
  });
  const [isSaving, setIsSaving] = useState(false);
  const [currentStep, setCurrentStep] = useState(1);
  const [errors, setErrors] = useState({});

  const totalSteps = 4;

  const activityLevels = [
    { value: 'sedentary', label: 'Sedentary', description: 'Little or no exercise' },
    { value: 'light', label: 'Light', description: 'Light exercise 1-3 days/week' },
    { value: 'moderate', label: 'Moderate', description: 'Moderate exercise 3-5 days/week' },
    { value: 'active', label: 'Active', description: 'Hard exercise 6-7 days/week' },
    { value: 'very_active', label: 'Very Active', description: 'Very hard exercise, physical job' }
  ];

  const dietaryOptions = [
    'Vegetarian', 'Vegan', 'Gluten-Free', 'Dairy-Free', 'Keto', 'Paleo', 'Mediterranean', 'Low-Carb'
  ];

  const healthGoalOptions = [
    'Weight Loss', 'Weight Gain', 'Muscle Building', 'Improved Energy', 
    'Better Sleep', 'Stress Management', 'Heart Health', 'General Wellness'
  ];

  const avatarOptions = [
    'avatar-1', 'avatar-2', 'avatar-3', 'avatar-4', 'avatar-5', 'avatar-6'
  ];

  useEffect(() => {
    if (user && isOpen) {
      setFormData({
        name: user.name || '',
        email: user.email || '',
        age: user.age || '',
        height: user.height || '',
        weight: user.weight || '',
        activity_level: user.activity_level || 'moderate',
        dietary_preferences: user.dietary_preferences || [],
        health_goals: user.health_goals || [],
        avatar: user.avatar || 'avatar-1'
      });
    }
  }, [user, isOpen]);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
    // Clear error when user starts typing
    if (errors[name]) {
      setErrors(prev => ({ ...prev, [name]: '' }));
    }
  };

  const handleArrayChange = (field, value) => {
    setFormData(prev => ({
      ...prev,
      [field]: prev[field].includes(value)
        ? prev[field].filter(item => item !== value)
        : [...prev[field], value]
    }));
  };

  const validateStep = (step) => {
    const newErrors = {};
    
    switch (step) {
      case 1:
        if (!formData.name.trim()) newErrors.name = 'Name is required';
        if (!formData.email.trim()) newErrors.email = 'Email is required';
        if (formData.email && !/\S+@\S+\.\S+/.test(formData.email)) {
          newErrors.email = 'Please enter a valid email';
        }
        break;
      case 2:
        if (!formData.age || formData.age < 13 || formData.age > 120) {
          newErrors.age = 'Please enter a valid age (13-120)';
        }
        if (!formData.height || formData.height < 100 || formData.height > 250) {
          newErrors.height = 'Please enter a valid height in cm (100-250)';
        }
        if (!formData.weight || formData.weight < 30 || formData.weight > 300) {
          newErrors.weight = 'Please enter a valid weight in kg (30-300)';
        }
        break;
      case 3:
        if (!formData.activity_level) {
          newErrors.activity_level = 'Please select an activity level';
        }
        break;
      case 4:
        // Optional step, no validation required
        break;
    }
    
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleNext = () => {
    if (validateStep(currentStep)) {
      setCurrentStep(prev => Math.min(prev + 1, totalSteps));
    }
  };

  const handlePrevious = () => {
    setCurrentStep(prev => Math.max(prev - 1, 1));
  };

  const handleSave = async () => {
    if (!validateStep(currentStep)) return;
    
    setIsSaving(true);
    try {
      await updateProfile(formData);
      if (onSave) onSave(formData);
      onClose();
    } catch (error) {
      console.error('Error updating profile:', error);
      setErrors({ general: 'Failed to save profile. Please try again.' });
    } finally {
      setIsSaving(false);
    }
  };

  const renderStep = () => {
    switch (currentStep) {
      case 1:
        return (
          <div className="space-y-4">
            <h3 className="text-xl font-semibold text-text-primary mb-4">Basic Information</h3>
            <div>
              <label className="block text-sm font-medium text-text-primary mb-2">
                Full Name *
              </label>
              <input
                type="text"
                name="name"
                value={formData.name}
                onChange={handleInputChange}
                className={`input ${errors.name ? 'border-red-500' : ''}`}
                placeholder="Enter your full name"
              />
              {errors.name && <p className="text-red-500 text-sm mt-1">{errors.name}</p>}
            </div>
            <div>
              <label className="block text-sm font-medium text-text-primary mb-2">
                Email *
              </label>
              <input
                type="email"
                name="email"
                value={formData.email}
                onChange={handleInputChange}
                className={`input ${errors.email ? 'border-red-500' : ''}`}
                placeholder="Enter your email"
              />
              {errors.email && <p className="text-red-500 text-sm mt-1">{errors.email}</p>}
            </div>
          </div>
        );

      case 2:
        return (
          <div className="space-y-4">
            <h3 className="text-xl font-semibold text-text-primary mb-4">Physical Information</h3>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div>
                <label className="block text-sm font-medium text-text-primary mb-2">
                  Age *
                </label>
                <input
                  type="number"
                  name="age"
                  value={formData.age}
                  onChange={handleInputChange}
                  className={`input ${errors.age ? 'border-red-500' : ''}`}
                  placeholder="Age"
                  min="13"
                  max="120"
                />
                {errors.age && <p className="text-red-500 text-sm mt-1">{errors.age}</p>}
              </div>
              <div>
                <label className="block text-sm font-medium text-text-primary mb-2">
                  Height (cm) *
                </label>
                <input
                  type="number"
                  name="height"
                  value={formData.height}
                  onChange={handleInputChange}
                  className={`input ${errors.height ? 'border-red-500' : ''}`}
                  placeholder="Height in cm"
                  min="100"
                  max="250"
                />
                {errors.height && <p className="text-red-500 text-sm mt-1">{errors.height}</p>}
              </div>
              <div>
                <label className="block text-sm font-medium text-text-primary mb-2">
                  Weight (kg) *
                </label>
                <input
                  type="number"
                  name="weight"
                  value={formData.weight}
                  onChange={handleInputChange}
                  className={`input ${errors.weight ? 'border-red-500' : ''}`}
                  placeholder="Weight in kg"
                  min="30"
                  max="300"
                />
                {errors.weight && <p className="text-red-500 text-sm mt-1">{errors.weight}</p>}
              </div>
            </div>
          </div>
        );

      case 3:
        return (
          <div className="space-y-4">
            <h3 className="text-xl font-semibold text-text-primary mb-4">Activity Level</h3>
            <div className="space-y-3">
              {activityLevels.map((level) => (
                <label
                  key={level.value}
                  className={`flex items-center p-4 rounded-theme border-2 cursor-pointer transition-theme ${
                    formData.activity_level === level.value
                      ? 'border-primary bg-primary/10'
                      : 'border-border hover:border-primary/50'
                  }`}
                >
                  <input
                    type="radio"
                    name="activity_level"
                    value={level.value}
                    checked={formData.activity_level === level.value}
                    onChange={handleInputChange}
                    className="sr-only"
                  />
                  <div className="flex-1">
                    <div className="font-medium text-text-primary">{level.label}</div>
                    <div className="text-sm text-text-secondary">{level.description}</div>
                  </div>
                  {formData.activity_level === level.value && (
                    <FaCheck className="w-5 h-5 text-primary" />
                  )}
                </label>
              ))}
            </div>
          </div>
        );

      case 4:
        return (
          <div className="space-y-6">
            <div>
              <h3 className="text-xl font-semibold text-text-primary mb-4">Choose Your Avatar</h3>
              <div className="grid grid-cols-3 md:grid-cols-6 gap-4 mb-6">
                {avatarOptions.map((avatar) => (
                  <button
                    key={avatar}
                    onClick={() => setFormData(prev => ({ ...prev, avatar }))}
                    className={`w-16 h-16 rounded-full border-4 transition-theme ${
                      formData.avatar === avatar
                        ? 'border-primary'
                        : 'border-border hover:border-primary/50'
                    }`}
                  >
                    <img
                      src={`/avatars/${avatar}.png`}
                      alt={`Avatar ${avatar}`}
                      className="w-full h-full rounded-full object-cover"
                      onError={(e) => {
                        e.target.style.display = 'none';
                        e.target.nextSibling.style.display = 'flex';
                      }}
                    />
                    <div className="w-full h-full rounded-full bg-gradient-to-br from-primary to-secondary flex items-center justify-center" style={{display: 'none'}}>
                      <FaUserCircle className="w-8 h-8 text-white" />
                    </div>
                  </button>
                ))}
              </div>
            </div>

            <div>
              <h4 className="text-lg font-medium text-text-primary mb-3">Dietary Preferences (Optional)</h4>
              <div className="flex flex-wrap gap-2">
                {dietaryOptions.map((option) => (
                  <button
                    key={option}
                    onClick={() => handleArrayChange('dietary_preferences', option)}
                    className={`px-3 py-2 rounded-full text-sm transition-theme ${
                      formData.dietary_preferences.includes(option)
                        ? 'bg-primary text-white'
                        : 'bg-surface-secondary text-text-secondary hover:bg-primary/20'
                    }`}
                  >
                    {option}
                  </button>
                ))}
              </div>
            </div>

            <div>
              <h4 className="text-lg font-medium text-text-primary mb-3">Health Goals (Optional)</h4>
              <div className="flex flex-wrap gap-2">
                {healthGoalOptions.map((goal) => (
                  <button
                    key={goal}
                    onClick={() => handleArrayChange('health_goals', goal)}
                    className={`px-3 py-2 rounded-full text-sm transition-theme ${
                      formData.health_goals.includes(goal)
                        ? 'bg-primary text-white'
                        : 'bg-surface-secondary text-text-secondary hover:bg-primary/20'
                    }`}
                  >
                    {goal}
                  </button>
                ))}
              </div>
            </div>
          </div>
        );

      default:
        return null;
    }
  };

  return (
    <AnimatePresence>
      {isOpen && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50 backdrop-blur-sm overflow-y-auto"
          onClick={onClose}
        >
          <motion.div
            initial={{ scale: 0.9, opacity: 0, y: 20 }}
            animate={{ scale: 1, opacity: 1, y: 0 }}
            exit={{ scale: 0.9, opacity: 0, y: 20 }}
            transition={{ type: 'spring', damping: 25, stiffness: 300 }}
            onClick={(e) => e.stopPropagation()}
            className="relative w-full max-w-2xl my-8"
          >
            <div className="bg-surface rounded-theme-xl shadow-theme-xl p-6 max-h-[90vh] overflow-y-auto">
              {/* Header */}
              <div className="flex items-center justify-between mb-6">
                <div>
                  <h2 className="text-2xl font-bold text-text-primary">
                    {user?.name ? 'Edit Profile' : 'Complete Your Profile'}
                  </h2>
                  <p className="text-text-secondary">
                    Step {currentStep} of {totalSteps}
                  </p>
                </div>
                <button 
                  onClick={onClose}
                  className="text-text-secondary hover:text-text-primary transition-theme"
                >
                  <FaTimes className="w-6 h-6" />
                </button>
              </div>

              {/* Progress Bar */}
              <div className="mb-6">
                <div className="flex justify-between mb-2">
                  {Array.from({ length: totalSteps }, (_, i) => (
                    <div
                      key={i}
                      className={`w-8 h-8 rounded-full flex items-center justify-center text-sm font-medium ${
                        i + 1 <= currentStep
                          ? 'bg-primary text-white'
                          : 'bg-surface-secondary text-text-secondary'
                      }`}
                    >
                      {i + 1}
                    </div>
                  ))}
                </div>
                <div className="w-full bg-surface-secondary rounded-full h-2">
                  <div
                    className="bg-primary h-2 rounded-full transition-all duration-300"
                    style={{ width: `${(currentStep / totalSteps) * 100}%` }}
                  />
                </div>
              </div>

              {/* Step Content */}
              <div className="mb-6">
                {renderStep()}
              </div>

              {/* Error Message */}
              {errors.general && (
                <div className="mb-4 p-3 bg-red-100 border border-red-400 text-red-700 rounded-theme">
                  {errors.general}
                </div>
              )}

              {/* Demo Mode Notice */}
              {isDemoMode && (
                <div className="mb-4 p-3 bg-yellow-100 border border-yellow-400 text-yellow-700 rounded-theme">
                  <FaInfoCircle className="w-4 h-4 inline mr-2" />
                  You're in demo mode. Changes will be saved locally only.
                </div>
              )}

              {/* Footer */}
              <div className="flex justify-between">
                <button
                  onClick={handlePrevious}
                  disabled={currentStep === 1}
                  className="btn btn--secondary disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  Previous
                </button>
                
                <div className="flex gap-2">
                  {currentStep < totalSteps ? (
                    <button
                      onClick={handleNext}
                      className="btn btn--primary"
                    >
                      Next
                    </button>
                  ) : (
                    <button
                      onClick={handleSave}
                      disabled={isSaving}
                      className="btn btn--primary disabled:opacity-50"
                    >
                      {isSaving ? (
                        <>
                          <FaSpinner className="w-4 h-4 mr-2 animate-spin" />
                          Saving...
                        </>
                      ) : (
                        'Save Profile'
                      )}
                    </button>
                  )}
                </div>
              </div>
            </div>
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );
};

export default UserProfileModal;