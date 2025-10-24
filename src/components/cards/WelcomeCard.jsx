import React from 'react';
import { 
  FaCog, 
  FaLinkedinIn, 
  FaTwitter, 
  FaInstagram, 
  FaRedditAlien, 
  FaFacebookF, 
  FaInfo, 
  FaFire, 
  FaChartLine,
  FaTiktok
} from 'react-icons/fa';
import { FaXTwitter } from 'react-icons/fa6';
import { useAuth } from '../../contexts/AuthContext';
import { demoUser } from '../../data/demo-user-data';

const WelcomeCard = ({ onTogglePanel }) => {
  const { user, isDemoMode } = useAuth();
  
  // Use demo user data if in demo mode, otherwise use authenticated user
  const currentUser = isDemoMode ? demoUser : user;
  
  return (
    <>
      {/* The CSS is included directly in the component file for simplicity.
        In a larger application, it's best practice to move this to a separate .css file.
      */}
      <style>{`
        /* --- Google Font Import --- */
        @import url('https://fonts.googleapis.com/css2?family=Lato:wght@400;700&display=swap');
        
        /* --- General Styling --- */
        .card-display-area {
          font-family: 'Lato', Arial, sans-serif;
          color: #333;
        }

        /* --- Main Card Container --- */
        .welcome-card-container {
          display: grid;
          grid-template-columns: 1fr 1fr;
          gap: 1.5rem;
          padding: 1.5rem;
          background: rgba(255, 255, 255, 0.1);
          backdrop-filter: blur(10px);
          border-radius: var(--border-radius-xl);
          border: 1px solid rgba(255, 255, 255, 0.2);
          box-shadow: var(--shadow-lg);
        }

        .welcome-card-container::before {
          content: '';
          position: absolute;
          top: 0;
          left: 0;
          right: 0;
          bottom: 0;
          background: url('data:image/svg+xml,<svg width="100" height="100" xmlns="http://www.w3.org/2000/svg"><defs><pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M 20 0 L 0 0 0 20" fill="none" stroke="white" stroke-width="0.5" opacity="0.1"/></pattern></defs><rect width="100" height="100" fill="url(%23grid)"/></svg>');
          opacity: 0.3;
          pointer-events: none;
        }

        /* --- Profile Main Section --- */
        .profile-main-section {
          flex: 1;
          background: linear-gradient(135deg, rgba(255, 255, 255, 0.15) 0%, rgba(255, 255, 255, 0.05) 100%);
          backdrop-filter: blur(15px);
          border-radius: var(--border-radius-lg);
          padding: 1.5rem;
          border: 1px solid rgba(255, 255, 255, 0.2);
          box-shadow: var(--shadow-md);
          transition: all 0.3s ease;
          position: relative;
        }

        .profile-main-section:hover {
          transform: translateY(-2px);
          box-shadow: var(--shadow-lg);
        }
        
        .profile-content {
          display: flex;
          align-items: center;
          gap: 16px;
          flex-wrap: wrap;
        }
        
        .profile-info {
          flex: 1;
          min-width: 250px;
        }
        
        .profile-header {
          display: flex;
          justify-content: space-between;
          align-items: center;
          margin-bottom: 12px;
          flex-wrap: wrap;
          gap: 8px;
        }
        
        .profile-details {
          margin: 12px 0;
        }
        
        .profile-details p {
          margin: 4px 0;
          font-size: 17px;
          color: var(--text-secondary);
          font-weight: 400;
        }
        .profile-image-wrapper {
          position: relative;
          width: 128px;
          height: 128px;
          border-radius: 50%;
          overflow: hidden;
          border: 2px solid rgba(255,255,255,0.2);
          box-shadow: var(--shadow-sm);
          background: var(--primary);
        }
        .profile-image {
          width: 100%;
          height: 100%;
          border-radius: 50%;
          object-fit: cover;
          border: 5px solid white;
          box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        }
        .joined-badge {
          position: absolute;
          bottom: -5px;
          right: -5px;
          width: 40px;
          height: 40px;
          background: var(--success);
          border-radius: 50%;
          display: flex;
          align-items: center;
          justify-content: center;
          color: white;
          font-size: 8px;
          font-weight: 600;
          text-align: center;
          border: 2px solid rgba(255,255,255,0.2);
          box-shadow: var(--shadow-sm);
        }
        .joined-badge .info-icon {
          font-size: 16px;
          margin-bottom: 2px;
        }

        /* --- Analysis Main Section --- */
        .analysis-main-section {
          flex: 1;
          background: linear-gradient(135deg, rgba(255, 255, 255, 0.15) 0%, rgba(255, 255, 255, 0.05) 100%);
          backdrop-filter: blur(15px);
          border-radius: var(--border-radius-lg);
          padding: 1.5rem;
          border: 1px solid rgba(255, 255, 255, 0.2);
          box-shadow: var(--shadow-md);
          transition: all 0.3s ease;
        }

        .analysis-main-section:hover {
          transform: translateY(-2px);
          box-shadow: var(--shadow-lg);
        }
        
        .analysis-content {
          display: flex;
          flex-direction: column;
          gap: 16px;
        }
        .user-name {
          display: flex;
          align-items: center;
          gap: 10px;
          font-size: 20px;
          font-weight: 700;
          color: var(--text-primary);
        }
        .user-name .settings-icon {
          color: rgba(255,255,255,0.7);
          cursor: pointer;
          transition: color 0.2s;
          font-size: 20px;
        }
        .user-name .settings-icon:hover {
          color: white;
        }
        /* Social Icons */
        .social-icons-top {
          display: flex;
          gap: 8px;
          margin-bottom: 16px;
          justify-content: flex-end;
          position: absolute;
          top: 16px;
          right: 16px;
        }
        
        .social-icons {
          display: flex;
          gap: 8px;
        }
        .social-icons a {
          font-size: 16px;
          transition: var(--transition);
          text-decoration: none;
        }
        .social-icons a:hover {
          transform: translateY(-1px);
        }
        .social-icons .facebook { color: #1877F2; }
        .social-icons .twitter { color: #1DA1F2; }
        .social-icons .instagram { color: #E4405F; }
        .social-icons .linkedin { color: #0A66C2; }
        .social-icons .tiktok { color: #000000; }
        .social-icons .reddit { color: #FF4500; }


        .wellness-button {
          background: var(--pastel-mint);
          color: var(--grey-700);
          border: 1px solid var(--grey-200);
          border-radius: var(--border-radius-md);
          padding: 12px 24px;
          font-size: 14px;
          font-weight: 700;
          cursor: pointer;
          transition: all 0.3s ease;
          box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
          text-transform: uppercase;
          letter-spacing: 0.5px;
        }
        .wellness-button:hover {
          background: var(--pastel-mint-hover);
          transform: translateY(-2px);
          box-shadow: 0 6px 20px rgba(0, 0, 0, 0.15);
          border-color: var(--grey-300);
        }

        /* Health Score Section */
        .health-score-section h3 {
          font-size: 16px;
          color: rgba(255,255,255,0.9);
          font-weight: 600;
          margin: 0 0 12px 0;
          text-transform: uppercase;
          letter-spacing: 1px;
        }
        .score-display {
          display: flex;
          align-items: flex-end;
          gap: 24px;
          flex-wrap: wrap;
        }
        .score-value {
          display: flex;
          align-items: baseline;
          gap: 8px;
        }
        .score-value .points {
          font-size: 56px;
          font-weight: bold;
          color: white;
          text-shadow: 0 2px 8px rgba(0,0,0,0.2);
        }
        .score-value .points-label {
          font-size: 18px;
          color: rgba(255,255,255,0.9);
          padding-bottom: 8px;
          font-weight: 600;
        }
        .score-streaks {
          display: flex;
          align-items: flex-end;
          gap: 16px;
          padding-bottom: 8px;
        }
        .streak-item {
          display: flex;
          flex-direction: column;
          align-items: center;
          color: #ff9500;
          background: rgba(255,255,255,0.15);
          padding: 8px 12px;
          border-radius: 8px;
          backdrop-filter: blur(10px);
        }
        .streak-item .date {
          font-size: 10px;
          color: rgba(255,255,255,0.8);
          margin-top: 4px;
          white-space: nowrap;
          font-weight: 600;
        }
        .fire-icon-sm { font-size: 18px; }
        .fire-icon-md { font-size: 24px; }
        .fire-icon-lg { font-size: 32px; }

        .score-history-link {
          margin-top: 12px;
          font-size: 13px;
          text-decoration: none;
          color: white;
          display: flex;
          align-items: center;
          gap: 6px;
          font-weight: 600;
          background: rgba(255,255,255,0.1);
          padding: 8px 16px;
          border-radius: 6px;
          width: fit-content;
          transition: all 0.2s;
        }
        .score-history-link:hover {
          background: rgba(255,255,255,0.2);
          transform: translateX(4px);
        }

        /* Today's Overview Section */
        .overview-section h3 {
          color: var(--text-primary);
          font-size: 14px;
          font-weight: 700;
          margin-bottom: 12px;
          display: flex;
          align-items: center;
          gap: 6px;
        }
        
        .overview-stats {
          display: flex;
          flex-wrap: wrap;
          gap: 6px;
          margin-bottom: 12px;
        }
        
        .stat-item {
          background: rgba(255, 255, 255, 0.05);
          padding: 6px 8px;
          border-radius: var(--border-radius-sm);
          text-align: center;
          border: 1px solid rgba(255, 255, 255, 0.05);
          flex: 1;
          min-width: 80px;
        }
        
        .stat-item .stat-icon {
          font-size: 14px;
          color: var(--primary);
          margin-bottom: 4px;
        }
        
        .stat-item .stat-value {
          font-size: 12px;
          font-weight: 600;
          color: var(--text-primary);
          margin: 0;
        }
        
        .stat-item .stat-label {
          font-size: 14px;
          color: var(--text-secondary);
          margin: 0;
          font-weight: 400;
        }

        /* Goals Progress Section */
        .goals-progress-section h3 {
          color: var(--text-primary);
          font-size: 14px;
          font-weight: 700;
          margin-bottom: 12px;
          display: flex;
          align-items: center;
          gap: 6px;
        }
        
        .goals-list {
          display: flex;
          flex-direction: column;
          gap: 8px;
        }
        
        .goal-item {
          background: rgba(255, 255, 255, 0.1);
          padding: 8px;
          border-radius: var(--border-radius-sm);
        }
        
        .goal-info {
          display: flex;
          justify-content: space-between;
          align-items: center;
          margin-bottom: 4px;
        }
        
        .goal-name {
          font-size: 17px;
          font-weight: 500;
          color: var(--text-primary);
        }
        
        .goal-progress {
          font-size: 15px;
          color: var(--text-secondary);
        }
        
        .goal-percentage {
          font-size: 15px;
          font-weight: 600;
          color: var(--text-primary);
          margin-bottom: 4px;
          text-align: right;
        }
        
        .goal-header {
          display: flex;
          justify-content: space-between;
          align-items: center;
          margin-bottom: 6px;
        }
        
        .goal-label {
          font-size: 12px;
          font-weight: 500;
          color: var(--text-primary);
          display: flex;
          align-items: center;
          gap: 4px;
        }
        
        .goal-value {
          font-size: 10px;
          color: var(--text-secondary);
        }
        
        .progress-bar {
          width: 100%;
          height: 4px;
          background: rgba(255, 255, 255, 0.2);
          border-radius: 2px;
          overflow: hidden;
        }
        
        .progress-fill {
          height: 100%;
          background: linear-gradient(90deg, var(--primary), var(--success));
          border-radius: 2px;
          transition: width 0.3s ease;
        }

        @media (max-width: 768px) {
          .welcome-card-container {
            flex-direction: column;
            padding: 12px;
            gap: 12px;
          }
          .profile-main-section, .analysis-main-section {
            padding: 12px;
          }
          .profile-content {
            flex-direction: column;
            text-align: center;
            gap: 12px;
          }
          .profile-info {
            min-width: auto;
          }
          .profile-image-wrapper {
            width: 100px;
            height: 100px;
            margin: 0 auto;
          }
          .joined-badge {
            width: 30px;
            height: 30px;
            font-size: 6px;
          }
          .user-name {
            font-size: 18px;
          }
          .overview-stats {
            flex-direction: column;
            gap: 6px;
          }
          .stat-item {
            min-width: auto;
          }
          .goals-list {
            gap: 6px;
          }
          .wellness-button {
            padding: 10px 20px;
            font-size: 12px;
          }
        }
        }
      `}</style>
      
      <div className="card-display-area">
        <div className="welcome-card-container">
          
          {/* PROFILE SECTION */}
          <div className="profile-main-section">
            <div className="social-icons-top">
              <a href="#" aria-label="Facebook" className="facebook"><FaFacebookF /></a>
              <a href="#" aria-label="Instagram" className="instagram"><FaInstagram /></a>
              <a href="#" aria-label="TikTok" className="tiktok"><FaTiktok /></a>
              <a href="#" aria-label="Reddit" className="reddit"><FaRedditAlien /></a>
              <a href="#" aria-label="X (Twitter)" className="twitter"><FaXTwitter /></a>
              <a href="#" aria-label="LinkedIn" className="linkedin"><FaLinkedinIn /></a>
            </div>
            <div className="profile-content">
              <div className="profile-image-wrapper">
                <img src={currentUser?.avatar || 'https://i.pravatar.cc/300?img=12'} alt={currentUser?.name || 'User'} className="profile-image" />
              </div>

              {/* Health Score */}
              <section className="health-score-section">
                <h3 className="text-lg font-semibold text-gray-800 dark:text-gray-100 mb-3">Health Score</h3>
                <div className="score-display mb-4">
                  <div className="score-value">
                    <span className="points text-4xl font-bold text-gray-800 dark:text-gray-100">92</span>
                    <span className="points-label text-lg text-gray-600 dark:text-gray-400">/100</span>
                  </div>
                  <div className="score-streaks">
                    <div className="streak-item bg-white/10 dark:bg-gray-700/50 backdrop-blur-sm rounded-lg p-2">
                      <FaFire className="fire-icon-sm text-orange-500" />
                      <span className="date text-xs text-gray-700 dark:text-gray-300">7 Days</span>
                    </div>
                    <div className="streak-item bg-white/10 dark:bg-gray-700/50 backdrop-blur-sm rounded-lg p-2">
                      <FaFire className="fire-icon-md text-orange-500" />
                      <span className="date text-xs text-gray-700 dark:text-gray-300">14 Days</span>
                    </div>
                    <div className="streak-item bg-white/10 dark:bg-gray-700/50 backdrop-blur-sm rounded-lg p-2">
                      <FaFire className="fire-icon-lg text-orange-500" />
                      <span className="date text-xs text-gray-700 dark:text-gray-300">28 Days</span>
                    </div>
                    <div className="streak-item bg-white/10 dark:bg-gray-700/50 backdrop-blur-sm rounded-lg p-2">
                      <FaFire className="fire-icon-sm text-orange-500" />
                      <span className="date text-xs text-gray-700 dark:text-gray-300">Today</span>
                    </div>
                  </div>
                </div>
                <a href="#" className="score-history-link">
                  <FaChartLine /> View Health History
                </a>
              </section>
              
              <div className="profile-info">
                <header className="profile-header mb-4">
                  <h1 className="user-name text-xl font-bold text-gray-800 dark:text-gray-100">
                    {currentUser?.name || 'User'} <FaCog className="settings-icon text-gray-600 dark:text-gray-400 hover:text-gray-800 dark:hover:text-gray-200" />
                  </h1>
                </header>

                <div className="profile-details space-y-2 mb-6">
                  <p className="text-gray-700 dark:text-gray-300">🎯 Goal: {currentUser?.goal || 'Set your wellness goal'}</p>
                  <p className="text-gray-700 dark:text-gray-300">💪 Current Streak: {currentUser?.currentStreak || 0} Days Strong!</p>
                  <p className="text-gray-700 dark:text-gray-300">Member Since {currentUser?.memberSince || 'Recently'}</p>
                </div>
                
                <button className="wellness-button w-full" onClick={onTogglePanel}>
                  Open Wellness Panel
                </button>
              </div>
            </div>
          </div>

          {/* ANALYSIS SECTION */}
          <div className="analysis-main-section">
            <div className="analysis-content space-y-6">
              
              {/* Today's Overview */}
              <section className="todays-overview-section">
                <h3 className="text-lg font-semibold text-gray-800 dark:text-gray-100 mb-3">Today's Overview</h3>
                <div className="overview-stats grid grid-cols-3 gap-3">
                  <div className="stat-item bg-white/10 dark:bg-gray-700/50 backdrop-blur-sm rounded-lg p-3 text-center">
                    <span className="stat-value block text-lg font-semibold text-gray-800 dark:text-gray-100">1,847</span>
                    <span className="stat-label block text-sm text-gray-600 dark:text-gray-400">Calories</span>
                  </div>
                  <div className="stat-item bg-white/10 dark:bg-gray-700/50 backdrop-blur-sm rounded-lg p-3 text-center">
                    <span className="stat-value block text-lg font-semibold text-gray-800 dark:text-gray-100">6.2</span>
                    <span className="stat-label block text-sm text-gray-600 dark:text-gray-400">Glasses Water</span>
                  </div>
                  <div className="stat-item bg-white/10 dark:bg-gray-700/50 backdrop-blur-sm rounded-lg p-3 text-center">
                    <span className="stat-value block text-lg font-semibold text-gray-800 dark:text-gray-100">7.5</span>
                    <span className="stat-label block text-sm text-gray-600 dark:text-gray-400">Hours Sleep</span>
                  </div>
                </div>
              </section>

              {/* Goals Progress */}
              <section className="goals-progress-section">
                <h3 className="text-lg font-semibold text-gray-800 dark:text-gray-100 mb-3">Goals Progress</h3>
                <div className="goals-list space-y-3">
                  <div className="goal-item bg-white/10 dark:bg-gray-700/50 backdrop-blur-sm rounded-lg p-3">
                    <div className="goal-info flex justify-between items-center mb-2">
                      <span className="goal-name font-medium text-gray-800 dark:text-gray-100">Daily Calories</span>
                      <span className="goal-progress text-sm text-gray-600 dark:text-gray-400">1,847 / 2,000 kcal</span>
                    </div>
                    <div className="goal-percentage text-right text-sm font-semibold text-green-600 dark:text-green-400 mb-1">92%</div>
                    <div className="progress-bar bg-gray-200 dark:bg-gray-600 rounded-full h-2">
                      <div className="progress-fill bg-gradient-to-r from-green-400 to-green-600 h-2 rounded-full" style={{width: '92%'}}></div>
                    </div>
                  </div>
                  <div className="goal-item bg-white/10 dark:bg-gray-700/50 backdrop-blur-sm rounded-lg p-3">
                    <div className="goal-info flex justify-between items-center mb-2">
                      <span className="goal-name font-medium text-gray-800 dark:text-gray-100">Water Intake</span>
                      <span className="goal-progress text-sm text-gray-600 dark:text-gray-400">6.2 / 8 glasses</span>
                    </div>
                    <div className="goal-percentage text-right text-sm font-semibold text-blue-600 dark:text-blue-400 mb-1">78%</div>
                    <div className="progress-bar bg-gray-200 dark:bg-gray-600 rounded-full h-2">
                      <div className="progress-fill bg-gradient-to-r from-blue-400 to-blue-600 h-2 rounded-full" style={{width: '78%'}}></div>
                    </div>
                  </div>
                  <div className="goal-item bg-white/10 dark:bg-gray-700/50 backdrop-blur-sm rounded-lg p-3">
                    <div className="goal-info flex justify-between items-center mb-2">
                      <span className="goal-name font-medium text-gray-800 dark:text-gray-100">Sleep</span>
                      <span className="goal-progress text-sm text-gray-600 dark:text-gray-400">7.5 / 8 hours</span>
                    </div>
                    <div className="goal-percentage text-right text-sm font-semibold text-purple-600 dark:text-purple-400 mb-1">94%</div>
                    <div className="progress-bar bg-gray-200 dark:bg-gray-600 rounded-full h-2">
                      <div className="progress-fill bg-gradient-to-r from-purple-400 to-purple-600 h-2 rounded-full" style={{width: '94%'}}></div>
                    </div>
                  </div>
                </div>
              </section>
              
            </div>
          </div>
        </div>
      </div>
    </>
  );
};

export default WelcomeCard;