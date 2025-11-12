import React, { useState, useEffect, useRef } from 'react';
import { Search, Settings, UserCircle, Star, Utensils, Smile, Bot, X } from 'lucide-react';
import { useTheme } from '../../contexts/ThemeContext';
import { useAuth } from '../../contexts/AuthContext';

// Particle component
const Particle = ({ type, style }) => {
  const [display, setDisplay] = useState(true);
  const particleRef = useRef(null);
  
  const angle = Math.random() * Math.PI * 2;
  const distance = 60 + Math.random() * 40;
  const toX = Math.cos(angle) * distance;
  const toY = Math.sin(angle) * distance;
  
  useEffect(() => {
    const element = particleRef.current;
    if (!element) return;
    
    const animation = element.animate([
      {
        opacity: 1,
        transform: `translate(0, 0) scale(1) rotate(0deg)`,
        filter: 'blur(0px)'
      },
      {
        opacity: 0,
        transform: `translate(${toX}px, ${toY}px) scale(0) rotate(270deg)`,
        filter: 'blur(3px)'
      }
    ], {
      duration: 600,
      easing: 'cubic-bezier(0.4, 0, 0.2, 1)'
    });
    
    animation.onfinish = () => setDisplay(false);
    
    return () => animation.cancel();
  }, [toX, toY]);
  
  if (!display) return null;
  
  return <div ref={particleRef} className={`particle particle-${type}`} style={style}></div>;
};

// Exploding Button
const ExplodingButton = ({ onClick, gradient, icon: Icon, children, className = "" }) => {
  const [particles, setParticles] = useState([]);
  const buttonRef = useRef(null);

  const createParticles = (event) => {
    const button = buttonRef.current;
    if (!button) return;

    const rect = button.getBoundingClientRect();
    const particleCount = 10 + Math.floor(Math.random() * 8);
    const newParticles = [];

    for (let i = 0; i < particleCount; i++) {
      const type = ['round', 'star', 'ring', 'square'][Math.floor(Math.random() * 4)];
      const size = type === 'star' ? 12 : type === 'ring' ? 10 : 8;
      
      const xPosition = Math.random() * rect.width;
      const yPosition = Math.random() * rect.height;
      
      const scale = 0.6 + Math.random() * 1.2;
      
      newParticles.push({
        id: Date.now() + i + Math.random(),
        type,
        style: {
          top: `${yPosition}px`,
          left: `${xPosition}px`,
          width: `${size}px`,
          height: `${size}px`,
          transform: `translate(-50%, -50%) scale(${scale})`,
        }
      });
    }

    setParticles(prev => [...prev, ...newParticles]);
    
    setTimeout(() => {
      setParticles(prev => prev.filter(p => !newParticles.find(np => np.id === p.id)));
    }, 700);
  };

  const handleClick = (e) => {
    createParticles(e);
    onClick?.(e);
  };

  return (
    <button
      ref={buttonRef}
      onClick={handleClick}
      className={`exploding-btn ${gradient} ${className}`}
    >
      <Icon className="btn-icon" />
      <span className="btn-text">{children}</span>
      <div className="particle-container">
        {particles.map((particle) => (
          <Particle
            key={particle.id}
            type={particle.type}
            style={particle.style}
          />
        ))}
      </div>
    </button>
  );
};

// Simple Modal Component
const SimpleModal = ({ isOpen, onClose, title, gradient, icon }) => {
  if (!isOpen) return null;
  
  return (
    <div 
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50 backdrop-blur-sm"
      onClick={onClose}
    >
      <div 
        className="bg-white dark:bg-slate-800 rounded-3xl shadow-2xl max-w-md w-full p-8"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center justify-between mb-6">
          <div className="flex items-center gap-3">
            <div className={`w-12 h-12 rounded-2xl flex items-center justify-center ${gradient}`}>
              {icon}
            </div>
            <h2 className="text-2xl font-bold text-slate-800 dark:text-white">{title}</h2>
          </div>
          <button 
            onClick={onClose}
            className="p-2 hover:bg-slate-100 dark:hover:bg-slate-700 rounded-xl transition-colors"
          >
            <X className="text-slate-600 dark:text-slate-400" />
          </button>
        </div>
        <div className="text-center py-8">
          <p className="text-slate-600 dark:text-slate-400 text-lg">
            {title} feature is ready! 🎉
          </p>
          <p className="text-sm text-slate-500 dark:text-slate-500 mt-2">
            Click the exploding buttons to see the particle effects!
          </p>
        </div>
        <button 
          onClick={onClose}
          className="w-full py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white rounded-xl font-semibold hover:shadow-lg transition-all"
        >
          Got it!
        </button>
      </div>
    </div>
  );
};

// Main Header Component
const Header = ({ sidebarOpen }) => {
  const { isDarkMode } = useTheme();
  const { user } = useAuth();
  const [isProfileOpen, setIsProfileOpen] = useState(false);
  const [activeModal, setActiveModal] = useState(null);

  const userAvatar = user?.avatar_url || 'https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=400&h=400&fit=crop';
  const userName = user?.firstName ? `${user.firstName} ${user.lastName || ''}`.trim() : user?.username || 'User';

  const profileRef = useRef(null);

  useEffect(() => {
    const handleClickOutside = (event) => {
      if (profileRef.current && !profileRef.current.contains(event.target)) {
        setIsProfileOpen(false);
      }
    };

    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  return (
    <>
      <header
        className={`modern-header flex items-center justify-between h-20 px-8 sticky top-0 z-20 transition-all duration-300 ${
          sidebarOpen ? 'left-64' : 'left-16'
        }`}
        style={{ paddingTop: '20px' }}
      >
        {/* Search */}
        <div className="modern-search-container">
          <Search className="absolute top-1/2 left-4 -translate-y-1/2 text-slate-400 dark:text-slate-500" size={20} />
          <input
            type="text"
            placeholder="Search health data..."
            className="modern-search"
          />
        </div>
        
        {/* Action Buttons */}
        <div className="flex items-center gap-4">
          <ExplodingButton
            onClick={() => setActiveModal('meal')}
            gradient="gradient-meal"
            icon={Utensils}
          >
            Meal Scanner
          </ExplodingButton>

          <ExplodingButton
            onClick={() => setActiveModal('mood')}
            gradient="gradient-mood"
            icon={Smile}
          >
            Mood Tracker
          </ExplodingButton>

          <ExplodingButton
            onClick={() => setActiveModal('ai')}
            gradient="gradient-ai"
            icon={Bot}
          >
            AI Buddy
          </ExplodingButton>
        </div>

        {/* Right Side Controls */}
        <div className="flex items-center gap-3">
          {/* User Profile */}
          <div className="relative" ref={profileRef}>
            <button
              onClick={() => setIsProfileOpen(!isProfileOpen)}
              className="user-profile-btn"
            >
              <img 
                src={userAvatar} 
                alt={userName}
                className="user-avatar-img"
              />
              <div className="user-info hidden lg:flex">
                <span className="user-greeting">Welcome back</span>
                <span className="user-name">{userName}</span>
              </div>
            </button>

            {isProfileOpen && (
              <div className="dropdown-modern profile-dropdown-modern">
                {/* Enhanced Profile Header */}
                <div className="profile-header-card">
                  <div className="profile-user-badge">
                    <img 
                      src={userAvatar} 
                      alt={userName}
                      className="profile-avatar-large"
                    />
                    <div className="profile-user-details">
                      <div className="profile-welcome-text">Hello,</div>
                      <div className="profile-user-name">{userName}</div>
                      <div className="profile-user-email">{user?.email}</div>
                    </div>
                  </div>
                  <div className="profile-status-badge">
                    <span className="status-dot"></span>
                    Active Now
                  </div>
                </div>

                {/* Menu Items */}
                <div>
                  <button className="dropdown-item">
                    <Settings size={18} />
                    Avatar Settings
                  </button>
                  <button className="dropdown-item">
                    <UserCircle size={18} />
                    View Profile
                  </button>
                  <button className="dropdown-item">
                    <Star size={18} />
                    Subscription Status
                  </button>
                  <button className="dropdown-item danger">
                    <svg className="w-[18px] h-[18px]" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
                    </svg>
                    Logout
                  </button>
                </div>
              </div>
            )}
          </div>
        </div>
      </header>

      {/* Modals */}
      <SimpleModal 
        isOpen={activeModal === 'meal'} 
        onClose={() => setActiveModal(null)}
        title="Meal Scanner"
        gradient="bg-gradient-to-br from-green-400 to-blue-500"
        icon={<Utensils className="text-white" size={24} />}
      />
      <SimpleModal 
        isOpen={activeModal === 'mood'} 
        onClose={() => setActiveModal(null)}
        title="Mood Tracker"
        gradient="bg-gradient-to-br from-purple-400 to-pink-500"
        icon={<Smile className="text-white" size={24} />}
      />
      <SimpleModal 
        isOpen={activeModal === 'ai'} 
        onClose={() => setActiveModal(null)}
        title="AI Buddy"
        gradient="bg-gradient-to-br from-indigo-400 to-purple-500"
        icon={<Bot className="text-white" size={24} />}
      />

      {/* Styles */}
      <style>{`
        /* Modern Header Styles */
        .modern-header {
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
          backdrop-filter: blur(20px) saturate(180%);
          border-bottom: 1px solid rgba(255, 255, 255, 0.1);
          box-shadow: 0 8px 32px rgba(102, 126, 234, 0.15);
          position: relative;
          overflow: hidden;
          transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        }

        .modern-header::before {
          content: '';
          position: absolute;
          top: 0;
          left: 0;
          right: 0;
          bottom: 0;
          background: linear-gradient(135deg, rgba(255, 255, 255, 0.1) 0%, rgba(255, 255, 255, 0.05) 100%);
          pointer-events: none;
        }

        .dark .modern-header {
          background: linear-gradient(135deg, #1a1c3d 0%, #2d3561 100%);
          border-bottom: 1px solid rgba(255, 255, 255, 0.05);
          box-shadow: 0 8px 32px rgba(26, 28, 61, 0.4);
        }

        .dark .modern-header::before {
          background: linear-gradient(135deg, rgba(255, 255, 255, 0.05) 0%, rgba(255, 255, 255, 0.02) 100%);
        }

        /* Modern Search */
        .modern-search-container {
          position: relative;
          width: 320px;
        }

        .modern-search {
          width: 100%;
          padding: 12px 16px 12px 48px;
          background: rgba(255, 255, 255, 0.15);
          border: 2px solid rgba(255, 255, 255, 0.2);
          border-radius: 16px;
          font-size: 14px;
          color: white;
          transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
          backdrop-filter: blur(10px);
        }

        .modern-search::placeholder {
          color: rgba(255, 255, 255, 0.7);
        }

        .modern-search:focus {
          background: rgba(255, 255, 255, 0.25);
          border-color: rgba(255, 255, 255, 0.4);
          box-shadow: 0 0 0 4px rgba(255, 255, 255, 0.1);
          outline: none;
        }

        .dark .modern-search {
          background: rgba(255, 255, 255, 0.1);
          border-color: rgba(255, 255, 255, 0.15);
          color: white;
        }

        .dark .modern-search:focus {
          background: rgba(255, 255, 255, 0.2);
          border-color: rgba(255, 255, 255, 0.3);
          box-shadow: 0 0 0 4px rgba(255, 255, 255, 0.05);
        }

        .modern-search-container .text-slate-400,
        .modern-search-container .text-slate-500 {
          color: rgba(255, 255, 255, 0.7) !important;
        }

        /* Exploding Buttons */
        .exploding-btn {
          position: relative;
          display: flex;
          align-items: center;
          gap: 10px;
          padding: 12px 24px;
          font-size: 14px;
          font-weight: 600;
          color: white;
          border: none;
          border-radius: 16px;
          cursor: pointer;
          overflow: hidden;
          box-shadow: 0 4px 14px rgba(0, 0, 0, 0.15);
          transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
          transform-style: preserve-3d;
        }

        .exploding-btn:hover {
          box-shadow: 0 8px 25px rgba(0, 0, 0, 0.25);
          transform: scale(1.05) translateY(-3px) rotateX(5deg);
        }

        .exploding-btn:active {
          transform: scale(0.95);
        }

        .exploding-btn .btn-icon {
          width: 22px;
          height: 22px;
          stroke-width: 2.5;
        }

        .exploding-btn .btn-text {
          font-size: 15px;
          letter-spacing: 0.3px;
        }

        .gradient-meal {
          background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
          box-shadow: 0 4px 15px rgba(240, 147, 251, 0.3);
        }

        .gradient-mood {
          background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
          box-shadow: 0 4px 15px rgba(79, 172, 254, 0.3);
        }

        .gradient-ai {
          background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
          box-shadow: 0 4px 15px rgba(67, 233, 123, 0.3);
        }

        .exploding-btn:hover {
          box-shadow: 0 8px 25px rgba(0, 0, 0, 0.3);
          transform: scale(1.05) translateY(-2px);
        }

        /* Particle Effects */
        .particle-container {
          position: absolute;
          inset: 0;
          pointer-events: none;
          overflow: visible;
        }

        .particle {
          position: absolute;
          pointer-events: none;
        }

        .particle-round {
          background: rgba(255, 255, 255, 0.9);
          border-radius: 50%;
          box-shadow: 0 0 8px rgba(255, 255, 255, 0.5);
        }

        .particle-star {
          background: rgba(255, 244, 184, 0.9);
          clip-path: polygon(50% 0%, 61% 35%, 98% 35%, 68% 57%, 79% 91%, 50% 70%, 21% 91%, 32% 57%, 2% 35%, 39% 35%);
          box-shadow: 0 0 10px rgba(255, 244, 184, 0.6);
        }

        .particle-ring {
          border: 2.5px solid rgba(255, 255, 255, 0.9);
          border-radius: 50%;
          box-shadow: 0 0 8px rgba(255, 255, 255, 0.5);
        }

        .particle-square {
          background: rgba(168, 216, 234, 0.9);
          border-radius: 2px;
          transform: rotate(45deg);
          box-shadow: 0 0 8px rgba(168, 216, 234, 0.5);
        }

        /* User Profile Button */
        .user-profile-btn {
          display: flex;
          align-items: center;
          gap: 12px;
          padding: 6px 14px 6px 6px;
          background: rgba(255, 255, 255, 0.15);
          border: 1px solid rgba(255, 255, 255, 0.2);
          border-radius: 14px;
          cursor: pointer;
          transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
          backdrop-filter: blur(10px);
          transform-style: preserve-3d;
        }

        .user-profile-btn:hover {
          background: rgba(255, 255, 255, 0.25);
          border-color: rgba(255, 255, 255, 0.4);
          transform: translateY(-3px) rotateX(5deg);
          box-shadow: 0 6px 20px rgba(0, 0, 0, 0.15);
        }

        .dark .user-profile-btn {
          background: rgba(255, 255, 255, 0.1);
          border-color: rgba(255, 255, 255, 0.15);
        }

        .dark .user-profile-btn:hover {
          background: rgba(255, 255, 255, 0.2);
          border-color: rgba(255, 255, 255, 0.3);
        }

        .user-avatar-img {
          width: 40px;
          height: 40px;
          border-radius: 12px;
          object-fit: cover;
          border: 2px solid rgba(255, 255, 255, 0.5);
          box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
        }

        .dark .user-avatar-img {
          border-color: rgba(71, 85, 105, 0.5);
        }

        .user-info {
          display: flex;
          flex-direction: column;
          align-items: flex-start;
        }

        .user-greeting {
          font-size: 11px;
          font-weight: 500;
          color: rgba(255, 255, 255, 0.8);
          text-transform: uppercase;
          letter-spacing: 0.5px;
        }

        .dark .user-greeting {
          color: rgba(255, 255, 255, 0.7);
        }

        .user-name {
          font-size: 14px;
          font-weight: 600;
          color: white;
          line-height: 1.2;
        }

        .dark .user-name {
          color: white;
        }

        /* Dropdown Menus */
        .dropdown-modern {
          position: absolute;
          top: calc(100% + 12px);
          right: 0;
          min-width: 280px;
          background: white;
          border-radius: 18px;
          box-shadow: 0 20px 60px rgba(0, 0, 0, 0.12);
          border: 1px solid rgba(226, 232, 240, 0.8);
          overflow: hidden;
          z-index: 50;
        }

        .dark .dropdown-modern {
          background: #1e293b;
          border-color: rgba(51, 65, 85, 0.8);
        }

        .dropdown-item {
          display: flex;
          align-items: center;
          gap: 12px;
          width: 100%;
          padding: 14px 20px;
          background: transparent;
          border: none;
          cursor: pointer;
          transition: all 0.2s ease;
          font-size: 14px;
          font-weight: 500;
          color: #334155;
        }

        .dark .dropdown-item {
          color: #e2e8f0;
        }

        .dropdown-item:hover {
          background: rgba(241, 245, 249, 0.8);
        }

        .dark .dropdown-item:hover {
          background: rgba(51, 65, 85, 0.8);
        }

        .dropdown-item.danger {
          color: #ef4444;
        }

        .dropdown-item.danger:hover {
          background: rgba(254, 226, 226, 0.5);
        }

        .dark .dropdown-item.danger:hover {
          background: rgba(127, 29, 29, 0.3);
        }

        /* Profile Dropdown Enhancement */
        .profile-dropdown-modern {
          min-width: 260px;
        }

        .profile-header-card {
          padding: 20px;
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
          color: white;
          border-bottom: none;
          position: relative;
          overflow: hidden;
        }

        .profile-header-card::before {
          content: '';
          position: absolute;
          top: 0;
          left: 0;
          right: 0;
          bottom: 0;
          background: linear-gradient(135deg, rgba(255, 255, 255, 0.1) 0%, rgba(255, 255, 255, 0.05) 100%);
          pointer-events: none;
        }

        .profile-user-badge {
          display: flex;
          align-items: center;
          gap: 14px;
          margin-bottom: 12px;
        }

        .profile-avatar-large {
          width: 56px;
          height: 56px;
          border-radius: 16px;
          object-fit: cover;
          border: 3px solid rgba(255, 255, 255, 0.3);
          box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
        }

        .profile-user-details {
          flex: 1;
        }

        .profile-welcome-text {
          font-size: 12px;
          font-weight: 600;
          color: rgba(255, 255, 255, 0.9);
          text-transform: uppercase;
          letter-spacing: 0.8px;
          margin-bottom: 4px;
        }

        .profile-user-name {
          font-size: 18px;
          font-weight: 700;
          color: white;
          line-height: 1.2;
        }

        .profile-user-email {
          font-size: 12px;
          color: rgba(255, 255, 255, 0.8);
          margin-top: 4px;
        }

        .profile-status-badge {
          display: inline-flex;
          align-items: center;
          gap: 6px;
          padding: 6px 12px;
          background: rgba(255, 255, 255, 0.2);
          border-radius: 20px;
          font-size: 11px;
          font-weight: 600;
          color: white;
          backdrop-filter: blur(10px);
        }

        .status-dot {
          width: 6px;
          height: 6px;
          background: #10b981;
          border-radius: 50%;
          animation: pulse-dot 2s ease-in-out infinite;
        }

        @keyframes pulse-dot {
          0%, 100% { opacity: 1; transform: scale(1); }
          50% { opacity: 0.7; transform: scale(1.2); }
        }
      `}</style>
    </>
  );
};

export default Header;