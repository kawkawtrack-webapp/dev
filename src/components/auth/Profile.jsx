import React, { useState, useRef, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Camera, Upload, User, Activity } from 'lucide-react';
import { updateAvatar, getUserProfile, calculateBMI, getBMICategory } from '../../services/profileService';
import { useAuth } from '../../contexts/AuthContext';

const Profile = () => {
  const { user, updateUser } = useAuth();
  const [avatarUrl, setAvatarUrl] = useState(user?.avatar_url || '');
  const [isUploading, setIsUploading] = useState(false);
  const [previewUrl, setPreviewUrl] = useState('');
  const fileInputRef = useRef(null);

  useEffect(() => {
    if (user?.avatar_url) {
      setAvatarUrl(user.avatar_url);
    }
  }, [user]);

  const handleFileSelect = (event) => {
    const file = event.target.files[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (e) => {
        setPreviewUrl(e.target.result);
      };
      reader.readAsDataURL(file);
    }
  };

  const handleUpload = async () => {
    if (!previewUrl) return;

    setIsUploading(true);
    try {
      // In a real implementation, you would upload the image to a storage service
      // For now, we'll use the data URL directly
      await updateAvatar(previewUrl);
      setAvatarUrl(previewUrl);
      setPreviewUrl('');
      
      // Update user context with new avatar
      const updatedProfile = await getUserProfile();
      updateUser(updatedProfile);
    } catch (error) {
      console.error('Error uploading avatar:', error);
    } finally {
      setIsUploading(false);
    }
  };

  const handleCancel = () => {
    setPreviewUrl('');
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
      className="max-w-md mx-auto p-6 bg-white rounded-lg shadow-md"
    >
      <h2 className="text-2xl font-bold text-center mb-6">Profile</h2>
      
      <div className="flex flex-col items-center mb-6">
        <div className="relative w-32 h-32 rounded-full overflow-hidden bg-gray-200 mb-4">
          {previewUrl ? (
            <img src={previewUrl} alt="Avatar preview" className="w-full h-full object-cover" />
          ) : avatarUrl ? (
            <img src={avatarUrl} alt="User avatar" className="w-full h-full object-cover" />
          ) : (
            <div className="w-full h-full flex items-center justify-center">
              <User size={48} className="text-gray-400" />
            </div>
          )}
        </div>
        
        <div className="flex space-x-2">
          <button
            onClick={() => fileInputRef.current?.click()}
            className="flex items-center px-4 py-2 bg-blue-500 text-white rounded-md hover:bg-blue-600 transition-colors"
          >
            <Camera size={16} className="mr-2" />
            Choose Photo
          </button>
          
          {previewUrl && (
            <>
              <button
                onClick={handleUpload}
                disabled={isUploading}
                className="flex items-center px-4 py-2 bg-green-500 text-white rounded-md hover:bg-green-600 transition-colors disabled:bg-gray-400"
              >
                <Upload size={16} className="mr-2" />
                {isUploading ? 'Uploading...' : 'Upload'}
              </button>
              
              <button
                onClick={handleCancel}
                className="px-4 py-2 bg-gray-300 text-gray-700 rounded-md hover:bg-gray-400 transition-colors"
              >
                Cancel
              </button>
            </>
          )}
        </div>
        
        <input
          ref={fileInputRef}
          type="file"
          accept="image/*"
          onChange={handleFileSelect}
          className="hidden"
        />
      </div>
      
      <div className="border-t pt-4">
        <h3 className="font-semibold mb-2">User Information</h3>
        <div className="space-y-2">
          <div>
            <span className="text-gray-600">Username:</span>
            <span className="ml-2 font-medium">{user?.username || 'N/A'}</span>
          </div>
          <div>
            <span className="text-gray-600">Email:</span>
            <span className="ml-2 font-medium">{user?.email || 'N/A'}</span>
          </div>
        </div>
      </div>
      
      {/* BMI Display */}
      {user?.height && user?.weight && (
        <div className="border-t pt-4">
          <h3 className="font-semibold mb-2 flex items-center">
            <Activity className="w-4 h-4 mr-2" />
            Health Metrics
          </h3>
          <div className="bg-blue-50 rounded-lg p-4 border border-blue-200">
            <div className="flex justify-between items-center">
              <div>
                <p className="text-sm text-blue-700 font-medium">Body Mass Index (BMI)</p>
                <p className="text-xs text-blue-600">
                  Based on height: {user.height}cm, weight: {user.weight}kg
                </p>
              </div>
              <div className="text-right">
                <p className="text-2xl font-bold text-blue-900">
                  {calculateBMI(user.height, user.weight)}
                </p>
                <p className="text-sm text-blue-700">
                  {getBMICategory(calculateBMI(user.height, user.weight))}
                </p>
              </div>
            </div>
          </div>
        </div>
      )}
    </motion.div>
  );
};

export default Profile;
