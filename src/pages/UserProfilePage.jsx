import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { useAuth } from '../contexts/AuthContext';
import { UserCircle, Edit } from 'lucide-react';
import UserProfileModal from '../components/modals/UserProfileModal';

const UserProfilePage = () => {
  const { user, isDemoMode } = useAuth();
  const [isModalOpen, setIsModalOpen] = useState(false);

  const activityLevels = [
    { value: 'sedentary', label: 'Sedentary' },
    { value: 'light', label: 'Light' },
    { value: 'moderate', label: 'Moderate' },
    { value: 'active', label: 'Active' },
    { value: 'very_active', label: 'Very Active' }
  ];

  const handleProfileSave = (profileData) => {
    // The modal handles the save operation
    console.log('Profile saved:', profileData);
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="max-w-4xl mx-auto"
    >
      <div className="bg-surface rounded-theme-xl shadow-theme-lg p-6 mb-6">
        <div className="flex items-center justify-between mb-6">
          <div className="flex items-center space-x-4">
            <div className="w-20 h-20 rounded-full bg-gradient-to-br from-primary to-secondary flex items-center justify-center">
              {user?.avatar ? (
                <img
                  src={user.avatar.startsWith('avatar-') 
                    ? `/avatars/${user.avatar}.png` 
                    : user.avatar
                  }
                  alt="User Avatar"
                  className="w-full h-full rounded-full object-cover"
                />
              ) : (
                <UserCircle className="w-12 h-12 text-white" />
              )}
            </div>
            <div>
              <h1 className="text-2xl font-bold text-text-primary">{user?.name || 'User'}</h1>
              <p className="text-text-secondary">{user?.email}</p>
              {isDemoMode && (
                <span className="inline-block px-2 py-1 text-xs bg-primary/20 text-primary rounded-full mt-1">
                  Demo Mode
                </span>
              )}
            </div>
          </div>
          <button
            onClick={() => setIsModalOpen(true)}
            className="btn btn--primary"
          >
            <Edit className="w-4 h-4 mr-2" />
            Edit Profile
          </button>
        </div>

        {/* Profile Display */}
        <div className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="space-y-4">
              <div>
                <h3 className="text-sm font-medium text-text-secondary mb-1">Age</h3>
                <p className="text-text-primary">{user?.age || 'Not specified'}</p>
              </div>
              <div>
                <h3 className="text-sm font-medium text-text-secondary mb-1">Height</h3>
                <p className="text-text-primary">{user?.height ? `${user.height} cm` : 'Not specified'}</p>
              </div>
              <div>
                <h3 className="text-sm font-medium text-text-secondary mb-1">Weight</h3>
                <p className="text-text-primary">{user?.weight ? `${user.weight} kg` : 'Not specified'}</p>
              </div>
            </div>
            <div className="space-y-4">
              <div>
                <h3 className="text-sm font-medium text-text-secondary mb-1">Activity Level</h3>
                <p className="text-text-primary">
                  {activityLevels.find(level => level.value === user?.activity_level)?.label || 'Not specified'}
                </p>
              </div>
              <div>
                <h3 className="text-sm font-medium text-text-secondary mb-1">Dietary Preferences</h3>
                <div className="flex flex-wrap gap-2">
                  {user?.dietary_preferences?.length > 0 ? (
                    user.dietary_preferences.map(pref => (
                      <span key={pref} className="px-2 py-1 bg-primary/20 text-primary rounded-full text-xs">
                        {pref}
                      </span>
                    ))
                  ) : (
                    <p className="text-text-primary">None specified</p>
                  )}
                </div>
              </div>
              <div>
                <h3 className="text-sm font-medium text-text-secondary mb-1">Health Goals</h3>
                <div className="flex flex-wrap gap-2">
                  {user?.health_goals?.length > 0 ? (
                    user.health_goals.map(goal => (
                      <span key={goal} className="px-2 py-1 bg-secondary/20 text-secondary rounded-full text-xs">
                        {goal}
                      </span>
                    ))
                  ) : (
                    <p className="text-text-primary">None specified</p>
                  )}
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* User Profile Modal */}
      <UserProfileModal
        isOpen={isModalOpen}
        onClose={() => setIsModalOpen(false)}
        onSave={handleProfileSave}
      />
    </motion.div>
  );
};

export default UserProfilePage;