import React, { useState, useEffect } from 'react';
import {
  FaGear,
  FaChartLine,
  FaUser,
  FaHeart,
  FaTrophy,
  FaCalendar,
  FaPersonRunning,
  FaFacebook,
  FaXTwitter,
  FaInstagram,
  FaLinkedin,
  FaYoutube,
  FaArrowLeft,
  FaXmark,
  FaRobot,
  FaPen,
  FaFloppyDisk,
  FaPencil
} from 'react-icons/fa6';
import { SiTiktok } from 'react-icons/si';

// Fallback component for icon errors
const SafeIcon = ({ icon: IconComponent, ...props }) => {
  try {
    return <IconComponent {...props} />;
  } catch (error) {
    console.error('Icon rendering error:', error);
    return <div className={`w-6 h-6 bg-gray-300 rounded`} {...props} />;
  }
};
import { useAuth } from '../../contexts/AuthContext';
import { demoUser } from '../../data/demo-user-data';
import TriviaCard from './TriviaCard';

const WelcomeCard = ({ onTogglePanel }) => {
  // Panels swapped: User Profile on left, Nutrients on right
  const { user, isLoading } = useAuth();
  const [motivationalQuote, setMotivationalQuote] = useState('');
  const [welcomeGreeting, setWelcomeGreeting] = useState('');
  const [showProfileModal, setShowProfileModal] = useState(false);
  const [isEditMode, setIsEditMode] = useState(false);
  
  // Avatar state for real-time updates
  const [avatarUrl, setAvatarUrl] = useState('');
  
  // Social media state
  const [socialMedia, setSocialMedia] = useState({
    facebook: '',
    twitter: '',
    instagram: '',
    linkedin: '',
    youtube: '',
    tiktok: ''
  });
  
  // Use authenticated user data
  const currentUser = user;
  
  // Initialize avatar URL from current user
  useEffect(() => {
    if (currentUser?.avatar_url) {
      setAvatarUrl(currentUser.avatar_url);
    }
  }, [currentUser]);
  
  // AI-generated welcome greetings that change on refresh
  const welcomeGreetings = [
    "Welcome back",
    "Hey there",
    "Good to see you",
    "Hello again",
    "Welcome home",
    "Hey superstar",
    "What's up",
    "Howdy",
    "Hey wellness warrior",
    "Welcome to your journey",
    "Hey health hero",
    "Greetings",
    "Salutations",
    "Hey there, champion"
  ];

  // AI-generated motivational quotes that change daily
  const motivationalQuotes = [
    "Every healthy choice you make today is an investment in your future self. 🌟",
    "Your wellness journey is uniquely yours - embrace each step with compassion. 💚",
    "Small daily improvements lead to stunning long-term results. Keep going! 🚀",
    "You are stronger than your cravings and wiser than your excuses. Believe in yourself! 💪",
    "Progress, not perfection. Every healthy meal, every workout, every good night's sleep matters. ✨",
    "Your body is your lifelong companion. Treat it with the love and care it deserves. 🌸",
    "Today's discipline is tomorrow's strength. You've got this! 🎯",
    "Wellness is not a destination but a way of life. Enjoy the journey! 🌈",
    "Every time you choose health, you're choosing a more vibrant, energetic life. 🦋",
    "Your future self will thank you for the healthy decisions you make today. 🌺",
    "Nourish your body, nurture your mind, and watch your spirit soar. ✨",
    "Healthy habits are the compound interest of self-improvement. Keep investing! 📈",
    "Your body hears everything your mind says. Speak kindly to yourself. 💝",
    "Progress over perfection - every small step counts towards your goals. 🏃‍♀️",
    "You are one healthy choice away from a better mood, more energy, and clearer mind. 🌞",
    "Self-care is not selfish; it's essential for showing up as your best self. 🌸",
    "Your wellness journey is a marathon, not a sprint. Pace yourself with love. 🏃‍♂️"
  ];
  
  useEffect(() => {
    // Set a random welcome greeting that changes on each refresh
    const randomGreeting = welcomeGreetings[Math.floor(Math.random() * welcomeGreetings.length)];
    setWelcomeGreeting(randomGreeting);
    
    // Set a random motivational quote that changes on each refresh
    const randomQuote = motivationalQuotes[Math.floor(Math.random() * motivationalQuotes.length)];
    setMotivationalQuote(randomQuote);
  }, []); // Empty dependency array ensures this runs on every component mount/refresh

  // Handle social media input changes
  const handleSocialMediaChange = (platform, value) => {
    setSocialMedia(prev => ({
      ...prev,
      [platform]: value
    }));
  };

  // Handle save social media settings
  const handleSaveSocialMedia = () => {
    // Here you would typically save to backend/context
    console.log('Saving profile settings:', {
      avatar_url: avatarUrl,
      socialMedia: socialMedia
    });
    setIsEditMode(false);
    // You can add API call here to save the data
  };

  // Handle edit mode toggle
  const handleEditProfile = () => {
    setIsEditMode(true);
  };

  // Handle avatar upload
  const handleAvatarUpload = (event) => {
    const file = event.target.files[0];
    if (file) {
      // Create a preview URL for immediate display
      const reader = new FileReader();
      reader.onload = (e) => {
        setAvatarUrl(e.target.result);
      };
      reader.readAsDataURL(file);
      
      // Here you would typically upload to your backend
      // For now, we'll just update the local state for real-time preview
    }
  };

  // Handle avatar URL change (for direct URL input)
  const handleAvatarUrlChange = (url) => {
    setAvatarUrl(url);
  };


  
  return (
    <>
      <div className="bg-gradient-to-br from-emerald-400/25 to-teal-400/25 backdrop-blur-sm rounded-2xl p-6 shadow-xl border border-emerald-200">
        {/* Header with greeting */}
        <div className="mb-6">
          <h2 className="text-3xl font-bold text-gray-800 mb-2">
            {welcomeGreeting}, {
              isLoading ? 'Loading...' : 
              currentUser?.full_name || currentUser?.name || currentUser?.email?.split('@')[0] || 'User'
            }!
          </h2>
          <p className="text-lg text-gray-700 ">{motivationalQuote}</p>
        </div>
        
        {/* Two cards layout */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Left Card - User Profile & Stats */}
          <div className="bg-white/80 backdrop-blur-sm rounded-xl p-6 shadow-lg hover:shadow-xl transition-all duration-300 hover:scale-105 cursor-pointer">
            <div className="relative mb-6">
              {/* Avatar - Centered */}
              <div className="flex flex-col items-center">
                <img
                  src={avatarUrl || currentUser?.avatar_url || 'https://via.placeholder.com/150'}
                  alt="User Avatar"
                  className="w-[195px] h-[195px] rounded-full border-4 border-emerald-300 shadow-lg cursor-pointer hover:scale-105 transition-transform duration-200"
                  onClick={() => setShowProfileModal(true)}
                  title="Click to view profile"
                />
                
                {/* User Title - Centered under the avatar */}
                <div className="mt-4 text-center">
                  <h3 className="text-xl font-bold text-gray-800">Wellness Enthusiast</h3>
                </div>
                
                {/* Social Icons - Centered below the Wellness Enthusiast text */}
                <div className="mt-3 flex space-x-3">
                  <SafeIcon icon={FaFacebook} className="text-blue-600 text-[28px] hover:text-blue-800 cursor-pointer transition-colors" />
                  <SafeIcon icon={FaXTwitter} className="text-black text-[28px] hover:text-gray-700 cursor-pointer transition-colors" />
                  <SafeIcon icon={FaInstagram} className="text-pink-600 text-[28px] hover:text-pink-800 cursor-pointer transition-colors" />
                  <SafeIcon icon={FaLinkedin} className="text-blue-700 text-[28px] hover:text-blue-900 cursor-pointer transition-colors" />
                </div>
              </div>
              
              {/* Stats - Positioned below avatar - 100px boxes */}
              <div className="mt-6">
                <div className="grid grid-cols-2 gap-4">
                  <div className="bg-emerald-50 rounded-lg p-4 text-center hover:bg-emerald-100 transition-colors h-[100px] flex flex-col justify-center">
                    <FaTrophy className="text-yellow-500 text-2xl mx-auto mb-2" />
                    <h4 className="font-bold text-gray-800 text-sm">Goals</h4>
                    <p className="text-xl font-bold text-emerald-600">7/10</p>
                  </div>
                  <div className="bg-blue-50 rounded-lg p-4 text-center hover:bg-blue-100 transition-colors h-[100px] flex flex-col justify-center">
                    <FaHeart className="text-red-500 text-2xl mx-auto mb-2" />
                    <h4 className="font-bold text-gray-800 text-sm">Health Score</h4>
                    <p className="text-xl font-bold text-blue-600">85</p>
                  </div>
                  <div className="bg-purple-50 rounded-lg p-4 text-center hover:bg-purple-100 transition-colors h-[100px] flex flex-col justify-center">
                    <FaCalendar className="text-purple-500 text-2xl mx-auto mb-2" />
                    <h4 className="font-bold text-gray-800 text-sm">Body Age</h4>
                    <p className="text-xl font-bold text-purple-600">28</p>
                  </div>
                  <div className="bg-orange-50 rounded-lg p-4 text-center hover:bg-orange-100 transition-colors h-[100px] flex flex-col justify-center">
                    <FaPersonRunning className="text-orange-500 text-2xl mx-auto mb-2" />
                    <h4 className="font-bold text-gray-800 text-sm">Streak</h4>
                    <p className="text-xl font-bold text-orange-600">12</p>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Right Card - Nutrients & AI Analysis */}
          <div className="bg-white rounded-xl shadow-lg p-6 space-y-6">
            {/* Nutrient Overview */}
            <div>
              <h3 className="text-lg font-semibold text-gray-800 mb-4">Nutrient Overview</h3>
              <div className="space-y-3">
                {[
                  { name: 'Carbs', value: 65, color: 'bg-blue-500' },
                  { name: 'Protein', value: 80, color: 'bg-emerald-500' },
                  { name: 'Fats', value: 45, color: 'bg-yellow-500' },
                  { name: 'Fiber', value: 70, color: 'bg-purple-500' },
                  { name: 'Sugar', value: 30, color: 'bg-red-500' }
                ].map((nutrient) => 
                  <div key={nutrient.name} className="flex items-center justify-between">
                    <span className="text-sm font-medium text-gray-700 w-16">{nutrient.name}</span>
                    <div className="flex-1 mx-3 bg-gray-200 rounded-full h-2">
                      <div 
                        className={`h-2 rounded-full ${nutrient.color}`}
                        style={{ width: `${nutrient.value}%` }}
                      ></div>
                    </div>
                    <span className="text-sm text-gray-600 w-8">{nutrient.value}%</span>
                  </div>
                )}
              </div>
              
              {/* Trivia Card */}
              <div className="mt-6">
                <TriviaCard />
              </div>
            </div>

            {/* AI Analysis */}
            <div>
              <h3 className="text-lg font-semibold text-gray-800 mb-4">AI Analysis</h3>
              <div className="bg-gradient-to-r from-emerald-50 to-blue-50 rounded-lg p-4">
                <div className="flex items-start space-x-3">
                  <FaRobot className="text-emerald-600 text-xl mt-1" />
                  <div>
                    <p className="text-sm text-gray-700 leading-relaxed">
                      Great protein intake today! Consider adding more fiber-rich foods like vegetables and whole grains to reach your daily goal.
                    </p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Enhanced Profile Modal with Social Media Settings */}
      {showProfileModal && 
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
          <div className="bg-white rounded-xl shadow-2xl max-w-lg w-full max-h-[90vh] overflow-y-auto">
            {/* Modal Header */}
            <div className="flex items-center justify-between p-6 border-b border-gray-200">
              <div className="flex items-center space-x-3">
                <button
                  onClick={() => {
                    setShowProfileModal(false);
                    setIsEditMode(false);
                  }}
                  className="p-2 hover:bg-gray-100 rounded-full transition-colors"
                >
                  <FaArrowLeft className="text-gray-600 text-lg" />
                </button>
                <h2 className="text-xl font-bold text-gray-800">
                  {isEditMode ? 'Edit Profile' : 'User Profile'}
                </h2>
              </div>
              <button
                onClick={() => {
                  setShowProfileModal(false);
                  setIsEditMode(false);
                }}
                className="p-2 hover:bg-gray-100 rounded-full transition-colors"
              >
                <FaXmark className="text-gray-600 text-lg" />
              </button>
            </div>

            {/* Modal Content */}
            <div className="p-6">
              {/* Avatar Section */}
              <div className="flex flex-col items-center mb-6">
                <div className="relative">
                  <img
                    src={avatarUrl || currentUser?.avatar_url || 'https://via.placeholder.com/150'}
                    alt="User Avatar"
                    className="w-32 h-32 rounded-full border-4 border-emerald-300 shadow-lg mb-4"
                  />
                  {isEditMode && 
                    <div className="absolute inset-0 flex items-center justify-center bg-black bg-opacity-50 rounded-full">
                      <label className="cursor-pointer text-white text-sm font-medium hover:text-emerald-200 transition-colors">
                        <FaPen className="text-lg mb-1" />
                        <input
                          type="file"
                          accept="image/*"
                          onChange={handleAvatarUpload}
                          className="hidden"
                        />
                      </label>
                    </div>
                  }
                </div>
                
                {isEditMode && 
                  <div className="w-full max-w-sm mb-4">
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Or enter avatar URL:
                    </label>
                    <input
                      type="url"
                      placeholder="https://example.com/avatar.jpg"
                      value={avatarUrl}
                      onChange={(e) => handleAvatarUrlChange(e.target.value)}
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 transition-colors text-sm"
                    />
                  </div>
                }
                
                <h3 className="text-2xl font-bold text-gray-800">
                  {isLoading ? 'Loading...' : 
                    currentUser?.full_name || currentUser?.name || currentUser?.email?.split('@')[0] || 'User'
                  }
                </h3>
                <p className="text-gray-600">Wellness Enthusiast</p>
              </div>

              {/* User Stats */}
              <div className="grid grid-cols-2 gap-4 mb-6">
                <div className="bg-emerald-50 rounded-lg p-4 text-center">
                  <div className="text-2xl font-bold text-emerald-600">{currentUser?.healthScore || 85}</div>
                  <div className="text-sm text-gray-600">Health Score</div>
                </div>
                <div className="bg-blue-50 rounded-lg p-4 text-center">
                  <div className="text-2xl font-bold text-blue-600">{currentUser?.bodyAge || 28}</div>
                  <div className="text-sm text-gray-600">Body Age</div>
                </div>
              </div>

              {/* User Info */}
              <div className="space-y-4 mb-6">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Email</label>
                  <div className="bg-gray-50 rounded-lg px-4 py-2 text-gray-800">
                    {currentUser?.email || 'user@example.com'}
                  </div>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Member Since</label>
                  <div className="bg-gray-50 rounded-lg px-4 py-2 text-gray-800">
                    {currentUser?.joinDate || 'January 2024'}
                  </div>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Goals Completed</label>
                  <div className="bg-gray-50 rounded-lg px-4 py-2 text-gray-800">
                    {currentUser?.goalsCompleted || 12} Goals
                  </div>
                </div>
              </div>

              {/* Social Media Settings Section */}
              <div className="border-t border-gray-200 pt-6">
                <div className="flex items-center justify-between mb-4">
                  <h3 className="text-lg font-semibold text-gray-800">Social Media Links</h3>
                  {!isEditMode && 
                    <button
                      onClick={handleEditProfile}
                      className="flex items-center space-x-2 text-emerald-600 hover:text-emerald-700 transition-colors"
                    >
                      <FaPencil className="text-sm" />
                      <span className="text-sm">Edit</span>
                    </button>
                  }
                </div>

                {isEditMode ? 
                  /* Edit Mode - Input Fields */
                  <div className="space-y-4">
                    <div>
                      <label className="flex items-center space-x-2 text-sm font-medium text-gray-700 mb-2">
                        <FaFacebook className="text-blue-600" />
                        <span>Facebook</span>
                      </label>
                      <input
                        type="text"
                        placeholder="https://facebook.com/yourprofile"
                        value={socialMedia.facebook}
                        onChange={(e) => handleSocialMediaChange('facebook', e.target.value)}
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 transition-colors"
                      />
                    </div>
                    
                    <div>
                      <label className="flex items-center space-x-2 text-sm font-medium text-gray-700 mb-2">
                        <FaXTwitter className="text-black" />
                        <span>Twitter/X</span>
                      </label>
                      <input
                        type="text"
                        placeholder="https://twitter.com/yourhandle"
                        value={socialMedia.twitter}
                        onChange={(e) => handleSocialMediaChange('twitter', e.target.value)}
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 transition-colors"
                      />
                    </div>
                    
                    <div>
                      <label className="flex items-center space-x-2 text-sm font-medium text-gray-700 mb-2">
                        <FaInstagram className="text-pink-600" />
                        <span>Instagram</span>
                      </label>
                      <input
                        type="text"
                        placeholder="https://instagram.com/yourprofile"
                        value={socialMedia.instagram}
                        onChange={(e) => handleSocialMediaChange('instagram', e.target.value)}
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 transition-colors"
                      />
                    </div>
                    
                    <div>
                      <label className="flex items-center space-x-2 text-sm font-medium text-gray-700 mb-2">
                        <FaLinkedin className="text-blue-700" />
                        <span>LinkedIn</span>
                      </label>
                      <input
                        type="text"
                        placeholder="https://linkedin.com/in/yourprofile"
                        value={socialMedia.linkedin}
                        onChange={(e) => handleSocialMediaChange('linkedin', e.target.value)}
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 transition-colors"
                      />
                    </div>
                    
                    <div>
                      <label className="flex items-center space-x-2 text-sm font-medium text-gray-700 mb-2">
                        <FaYoutube className="text-red-600" />
                        <span>YouTube</span>
                      </label>
                      <input
                        type="text"
                        placeholder="https://youtube.com/c/yourchannel"
                        value={socialMedia.youtube}
                        onChange={(e) => handleSocialMediaChange('youtube', e.target.value)}
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 transition-colors"
                      />
                    </div>
                    
                    <div>
                      <label className="flex items-center space-x-2 text-sm font-medium text-gray-700 mb-2">
                        <SiTiktok className="text-black" />
                        <span>TikTok</span>
                      </label>
                      <input
                        type="text"
                        placeholder="https://tiktok.com/@yourhandle"
                        value={socialMedia.tiktok}
                        onChange={(e) => handleSocialMediaChange('tiktok', e.target.value)}
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 transition-colors"
                      />
                    </div>
                  </div>
                 : 
                  /* View Mode - Display Links */
                  <div className="space-y-3">
                    {[
                      { platform: 'facebook', icon: FaFacebook, color: 'text-blue-600', label: 'Facebook' },
                      { platform: 'twitter', icon: FaXTwitter, color: 'text-black', label: 'Twitter/X' },
                      { platform: 'instagram', icon: FaInstagram, color: 'text-pink-600', label: 'Instagram' },
                      { platform: 'linkedin', icon: FaLinkedin, color: 'text-blue-700', label: 'LinkedIn' },
                      { platform: 'youtube', icon: FaYoutube, color: 'text-red-600', label: 'YouTube' },
                      { platform: 'tiktok', icon: SiTiktok, color: 'text-black', label: 'TikTok' }
                    ].map(({ platform, icon: Icon, color, label }) =>
                      <div key={platform} className="flex items-center justify-between py-2">
                        <div className="flex items-center space-x-3">
                          <SafeIcon icon={Icon} className={`${color} text-lg`} />
                          <span className="text-gray-700">{label}</span>
                        </div>
                        <div className="text-sm text-gray-500">
                          {socialMedia[platform] || 'Not set'}
                        </div>
                      </div>
                    )}
                  </div>
                }
              </div>

              {/* Action Buttons */}
              <div className="flex space-x-3 mt-6">
                {isEditMode ? 
                  <>
                    <button
                      onClick={handleSaveSocialMedia}
                      className="flex-1 bg-emerald-600 text-white py-2 px-4 rounded-lg hover:bg-emerald-700 transition-colors flex items-center justify-center space-x-2"
                    >
                      <FaFloppyDisk className="text-sm" />
                      <span>Save Changes</span>
                    </button>
                    <button
                      onClick={() => setIsEditMode(false)}
                      className="flex-1 bg-gray-200 text-gray-800 py-2 px-4 rounded-lg hover:bg-gray-300 transition-colors"
                    >
                      Cancel
                    </button>
                  </>
                 : 
                  <>
                    <button
                      onClick={handleEditProfile}
                      className="flex-1 bg-emerald-600 text-white py-2 px-4 rounded-lg hover:bg-emerald-700 transition-colors flex items-center justify-center space-x-2"
                    >
                      <FaPencil className="text-sm" />
                      <span>Edit Profile</span>
                    </button>
                    <button
                      onClick={() => setShowProfileModal(false)}
                      className="flex-1 bg-gray-200 text-gray-800 py-2 px-4 rounded-lg hover:bg-gray-300 transition-colors"
                    >
                      Close
                    </button>
                  </>
                }
              </div>
            </div>
          </div>
        </div>
      }


    </>
  );
};

export default WelcomeCard;