import { Sun, Droplets, BarChart3, Footprints, Target, Crown, MessageSquare, Dumbbell, Sword, GraduationCap, Shield, Star, Users, Zap, Globe, Clock } from 'lucide-react';
import { useState, useEffect } from 'react';

const QuestBoard = () => {
  const [flashTimer, setFlashTimer] = useState({ hours: 1, minutes: 47 });

  useEffect(() => {
    const timer = setInterval(() => {
      setFlashTimer(prev => {
        if (prev.minutes > 0) {
          return { ...prev, minutes: prev.minutes - 1 };
        } else if (prev.hours > 0) {
          return { hours: prev.hours - 1, minutes: 59 };
        }
        return prev;
      });
    }, 60000);

    return () => clearInterval(timer);
  }, []);

  const QuestCard = ({ title, points, description, icon, badge, progress, buttonText, buttonAction, isFlash = false }) => {
    const badgeColors = {
      green: 'bg-green-500',
      blue: 'bg-blue-500',
      purple: 'bg-purple-500',
      gold: 'bg-yellow-500'
    };

    return (
      <div className={`bg-white border-2 rounded-lg p-4 hover:shadow-lg transition-all ${isFlash ? 'border-yellow-400 bg-gradient-to-br from-yellow-50 to-orange-50 animate-pulse' : 'border-gray-200'}`}>
        <div className="flex items-start justify-between mb-3">
          <div className="flex items-center gap-3">
            <div className="text-2xl">{icon}</div>
            <div>
              <div className="flex items-center gap-2">
                <h4 className="font-bold text-blue-900">{title}</h4>
                <span className={`${badgeColors[badge]} text-white text-xs px-2 py-1 rounded-full font-bold`}>
                  {points} pts
                </span>
              </div>
              <p className="text-sm text-gray-600">{description}</p>
            </div>
          </div>
          {isFlash && (
            <div className="flex items-center gap-1 text-orange-600 text-sm font-bold">
              <Clock className="w-4 h-4" />
              {flashTimer.hours}h {flashTimer.minutes}m
            </div>
          )}
        </div>
        
        {progress && (
          <div className="mb-3">
            <div className="flex justify-between text-sm mb-1">
              <span className="text-gray-600">Progress</span>
              <span className="font-bold text-blue-900">{progress.current}/{progress.total}</span>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div 
                className="bg-blue-500 h-2 rounded-full transition-all duration-500"
                style={{ width: `${(progress.current / progress.total) * 100}%` }}
              ></div>
            </div>
          </div>
        )}
        
        {buttonText && (
          <button 
            onClick={buttonAction}
            className={`w-full py-2 rounded-lg font-medium transition-colors ${
              isFlash 
                ? 'bg-orange-500 text-white hover:bg-orange-600' 
                : 'bg-blue-500 text-white hover:bg-blue-600'
            }`}
          >
            {buttonText}
          </button>
        )}
      </div>
    );
  };

  const ChecklistItem = ({ label, completed }) => (
    <div className="flex items-center gap-2">
      <div className={`w-4 h-4 rounded border-2 flex items-center justify-center ${completed ? 'bg-green-500 border-green-500' : 'border-gray-300'}`}>
        {completed && <span className="text-white text-xs">✓</span>}
      </div>
      <span className={`text-sm ${completed ? 'text-green-600 line-through' : 'text-gray-700'}`}>{label}</span>
    </div>
  );

  const StreakDays = ({ current, total }) => (
    <div className="flex gap-1">
      {Array.from({ length: total }, (_, i) => (
        <div 
          key={i}
          className={`w-6 h-6 rounded-full flex items-center justify-center text-xs font-bold ${
            i < current ? 'bg-green-500 text-white' : 'bg-gray-200 text-gray-400'
          }`}
        >
          {i < current ? '✓' : i + 1}
        </div>
      ))}
    </div>
  );

  return (
    <div className="space-y-6">
      <div className="flex items-center gap-3 mb-6">
        <Target className="w-8 h-8 text-orange-500" />
        <h2 className="text-2xl font-bold text-blue-900">Quest Board - Complete Missions!</h2>
      </div>

      {/* Quick Wins */}
      <div>
        <h3 className="text-lg font-bold text-blue-900 mb-4 flex items-center gap-2">
          <span className="bg-green-500 text-white px-2 py-1 rounded text-sm">Quick Wins</span>
          10-50 pts
        </h3>
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-4">
          <QuestCard
            title="Morning Check-in"
            points={10}
            description="☀️ Log mood before 9 AM"
            icon={<Sun className="w-6 h-6 text-yellow-500" />}
            badge="green"
            buttonText="Complete Now"
            buttonAction={() => console.log('Morning check-in')}
          />
          <QuestCard
            title="Water Warrior"
            points={20}
            description="💧 Log 8 glasses"
            icon={<Droplets className="w-6 h-6 text-blue-500" />}
            badge="green"
            progress={{ current: 5, total: 8 }}
            buttonText="+1 Glass"
            buttonAction={() => console.log('Add water')}
          />
          <QuestCard
            title="Calorie Tracker"
            points={30}
            description="📊 Log 3 meals"
            icon={<BarChart3 className="w-6 h-6 text-green-500" />}
            badge="green"
            progress={{ current: 2, total: 3 }}
            buttonText="Add Meal"
            buttonAction={() => console.log('Add meal')}
          />
          <QuestCard
            title="Step Counter"
            points={25}
            description="👟 Hit 5,000 steps"
            icon={<Footprints className="w-6 h-6 text-purple-500" />}
            badge="green"
            progress={{ current: 3247, total: 5000 }}
          />
        </div>
      </div>

      {/* Daily Quests */}
      <div>
        <h3 className="text-lg font-bold text-blue-900 mb-4 flex items-center gap-2">
          <span className="bg-blue-500 text-white px-2 py-1 rounded text-sm">Daily Quests</span>
          50-150 pts
        </h3>
        <div className="grid md:grid-cols-2 gap-4">
          <div className="bg-white border-2 border-gray-200 rounded-lg p-4">
            <div className="flex items-center gap-3 mb-3">
              <Target className="w-6 h-6 text-blue-500" />
              <div>
                <div className="flex items-center gap-2">
                  <h4 className="font-bold text-blue-900">Perfect Trio</h4>
                  <span className="bg-blue-500 text-white text-xs px-2 py-1 rounded-full font-bold">100 pts</span>
                </div>
                <p className="text-sm text-gray-600">🎯 Log food + mood + exercise</p>
              </div>
            </div>
            <div className="space-y-2">
              <ChecklistItem label="Food" completed={true} />
              <ChecklistItem label="Mood" completed={true} />
              <ChecklistItem label="Exercise" completed={false} />
            </div>
          </div>

          <QuestCard
            title="Consistency King"
            points={75}
            description="👑 Complete all daily goals"
            icon={<Crown className="w-6 h-6 text-yellow-500" />}
            badge="blue"
            progress={{ current: 4, total: 5 }}
          />
          
          <QuestCard
            title="Social Butterfly"
            points={60}
            description="🦋 Comment on 3 posts"
            icon={<MessageSquare className="w-6 h-6 text-pink-500" />}
            badge="blue"
            progress={{ current: 1, total: 3 }}
          />
          
          <QuestCard
            title="Fitness Fanatic"
            points={120}
            description="💪 Complete any workout"
            icon={<Dumbbell className="w-6 h-6 text-red-500" />}
            badge="blue"
            buttonText="Start"
            buttonAction={() => console.log('Start workout')}
          />
        </div>
      </div>

      {/* Weekly Challenges */}
      <div>
        <h3 className="text-lg font-bold text-blue-900 mb-4 flex items-center gap-2">
          <span className="bg-purple-500 text-white px-2 py-1 rounded text-sm">Weekly Challenges</span>
          200-500 pts
        </h3>
        <div className="grid md:grid-cols-3 gap-4">
          <div className="bg-white border-2 border-gray-200 rounded-lg p-4">
            <div className="flex items-center gap-3 mb-3">
              <Sword className="w-6 h-6 text-purple-500" />
              <div>
                <div className="flex items-center gap-2">
                  <h4 className="font-bold text-blue-900">Seven Day Samurai</h4>
                  <span className="bg-purple-500 text-white text-xs px-2 py-1 rounded-full font-bold">350 pts</span>
                </div>
                <p className="text-sm text-gray-600">🗡️ 7-day logging streak</p>
              </div>
            </div>
            <div className="mb-2">
              <StreakDays current={5} total={7} />
            </div>
            <div className="text-sm text-gray-600">Day 5/7</div>
          </div>

          <div className="bg-white border-2 border-gray-200 rounded-lg p-4">
            <div className="flex items-center gap-3 mb-3">
              <GraduationCap className="w-6 h-6 text-blue-500" />
              <div>
                <div className="flex items-center gap-2">
                  <h4 className="font-bold text-blue-900">Macro Master</h4>
                  <span className="bg-purple-500 text-white text-xs px-2 py-1 rounded-full font-bold">400 pts</span>
                </div>
                <p className="text-sm text-gray-600">🎓 Hit targets 5 days</p>
              </div>
            </div>
            <div className="mb-2">
              <div className="flex justify-between text-sm mb-1">
                <span className="text-gray-600">Progress</span>
                <span className="font-bold text-blue-900">3/5</span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div className="bg-purple-500 h-2 rounded-full" style={{ width: '60%' }}></div>
              </div>
            </div>
            <div className="text-xs text-green-600 font-bold">Bonus: +100 if all 7</div>
          </div>

          <QuestCard
            title="Workout Warrior"
            points={450}
            description="⚔️ 5 workouts this week"
            icon={<Shield className="w-6 h-6 text-red-500" />}
            badge="purple"
            progress={{ current: 3, total: 5 }}
          />
        </div>
      </div>

      {/* Monthly Epics */}
      <div>
        <h3 className="text-lg font-bold text-blue-900 mb-4 flex items-center gap-2">
          <span className="bg-yellow-500 text-white px-2 py-1 rounded text-sm">Monthly Epics</span>
          1000+ pts
        </h3>
        <div className="grid md:grid-cols-2 gap-4">
          <div className="bg-gradient-to-br from-yellow-50 to-yellow-100 border-2 border-yellow-300 rounded-lg p-4">
            <div className="flex items-center gap-3 mb-3">
              <Star className="w-6 h-6 text-yellow-500" />
              <div>
                <div className="flex items-center gap-2">
                  <h4 className="font-bold text-blue-900">Transformation Legend</h4>
                  <span className="bg-yellow-500 text-white text-xs px-2 py-1 rounded-full font-bold">2000 pts</span>
                </div>
                <p className="text-sm text-gray-600">🌟 30-day perfect tracking</p>
              </div>
            </div>
            <div className="mb-2">
              <div className="text-sm text-gray-600 mb-1">Day 23/30</div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div className="bg-yellow-500 h-2 rounded-full" style={{ width: '77%' }}></div>
              </div>
            </div>
            <div className="text-xs text-purple-600 font-bold">Unlocks: Badge + premium</div>
          </div>

          <QuestCard
            title="Wellness Titan"
            points={1500}
            description="🦸 20 workouts this month"
            icon={<Dumbbell className="w-6 h-6 text-blue-500" />}
            badge="gold"
            progress={{ current: 14, total: 20 }}
          />
        </div>
      </div>

      {/* Special Events */}
      <div>
        <h3 className="text-lg font-bold text-blue-900 mb-4">Special Events</h3>
        <div className="grid md:grid-cols-2 gap-4">
          <QuestCard
            title="Flash Quest"
            points={200}
            description="⚡ Log workout in 2 hours!"
            icon={<Zap className="w-6 h-6 text-yellow-500" />}
            badge="gold"
            buttonText="Complete Now"
            buttonAction={() => console.log('Flash quest')}
            isFlash={true}
          />

          <div className="bg-gradient-to-br from-blue-50 to-green-50 border-2 border-blue-200 rounded-lg p-4">
            <div className="flex items-center gap-3 mb-3">
              <Globe className="w-6 h-6 text-blue-500" />
              <div>
                <h4 className="font-bold text-blue-900">Community Goal</h4>
                <p className="text-sm text-gray-600">🌍 5,000 users to unlock</p>
              </div>
            </div>
            <div className="mb-2">
              <div className="flex justify-between text-sm mb-1">
                <span className="text-gray-600">Progress</span>
                <span className="font-bold text-blue-900">4,237/5,000</span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div className="bg-green-500 h-2 rounded-full" style={{ width: '85%' }}></div>
              </div>
            </div>
            <div className="text-xs text-green-600 font-bold">Everyone gets 500 pts</div>
          </div>
        </div>
      </div>

      {/* Multipliers Box */}
      <div className="bg-gradient-to-br from-purple-50 to-blue-50 border-2 border-purple-200 rounded-lg p-4">
        <h3 className="font-bold text-blue-900 mb-3">Active Multipliers</h3>
        <div className="grid grid-cols-2 md:grid-cols-5 gap-2 text-sm">
          <div className="bg-white rounded p-2 text-center">
            <div className="font-bold text-purple-600">Combo</div>
            <div className="text-xs text-gray-600">3 in row: +50%</div>
          </div>
          <div className="bg-white rounded p-2 text-center">
            <div className="font-bold text-orange-600">Perfect Day</div>
            <div className="text-xs text-gray-600">2x next day</div>
          </div>
          <div className="bg-white rounded p-2 text-center">
            <div className="font-bold text-green-600">Weekend</div>
            <div className="text-xs text-gray-600">+25%</div>
          </div>
          <div className="bg-white rounded p-2 text-center">
            <div className="font-bold text-blue-600">Early Bird</div>
            <div className="text-xs text-gray-600">+10 pts</div>
          </div>
          <div className="bg-white rounded p-2 text-center">
            <div className="font-bold text-purple-600">Night Owl</div>
            <div className="text-xs text-gray-600">+5 pts</div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default QuestBoard;