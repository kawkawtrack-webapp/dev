import { ChevronDown, Users, Search, Plus, Heart } from 'lucide-react';
import { useState } from 'react';

const CommunityForumCard = () => {
  const [isExpanded, setIsExpanded] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');
  const [activeFilter, setActiveFilter] = useState('All Posts');

  const categories = ['All Posts', 'Success Stories', 'Nutrition', 'Exercise & Activities', 'Motivation', 'Tips & Tricks', 'Questions'];

  return (
    <div className="bg-gray-50 rounded-xl shadow-sm border border-gray-200 mb-4">
      {/* Header */}
      <div 
        onClick={() => setIsExpanded(!isExpanded)}
        className="flex items-center justify-between p-4 cursor-pointer hover:bg-gray-100 transition-colors rounded-t-xl"
      >
        <div className="flex items-center gap-3">
          <Users className="w-6 h-6 text-blue-500" />
          <h2 className="text-xl font-bold text-gray-700">Community Forum</h2>
        </div>
        <ChevronDown className={`w-5 h-5 transition-transform duration-300 ${isExpanded ? 'rotate-180' : ''}`} />
      </div>
      
      {/* Content */}
      <div className={`transition-all duration-300 ease-in-out overflow-hidden ${isExpanded ? 'max-h-[5000px]' : 'max-h-0'}`}>
        <div className="p-6">
          <div className="text-center mb-6">
            <div className="w-16 h-16 bg-blue-100 rounded-full flex items-center justify-center mx-auto mb-4 shadow-sm">
              <Users className="w-8 h-8 text-blue-500" />
            </div>
            <h3 className="text-2xl font-bold text-gray-700 mb-2">Connect with the Community</h3>
            <p className="text-gray-600">Share, support, and learn from each other on your wellness journey</p>
          </div>

          {/* Search and Filters */}
          <div className="mb-6">
            <div className="flex gap-2 mb-4">
              <div className="flex-1 relative">
                <Search className="absolute left-3 top-3 w-5 h-5 text-gray-400" />
                <input 
                  type="text"
                  placeholder="Search posts, topics, or tags..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-xl focus:outline-none focus:ring-2 focus:ring-orange-500 bg-white"
                />
              </div>
              <button className="bg-orange-500 text-white px-4 py-2 rounded-xl flex items-center gap-2 hover:bg-orange-600 transition-colors shadow-sm">
                <Plus className="w-5 h-5" />
                New Post
              </button>
            </div>
            <div className="flex flex-wrap gap-2">
              {categories.map((cat) => (
                <button 
                  key={cat} 
                  onClick={() => setActiveFilter(cat)}
                  className={`px-3 py-1 rounded-xl text-sm transition-colors ${
                    activeFilter === cat 
                      ? 'bg-orange-500 text-white shadow-sm' 
                      : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                  }`}
                >
                  {cat}
                </button>
              ))}
            </div>
          </div>

          {/* Forum Posts */}
          <div className="space-y-4">
            {/* Pinned Post */}
            <div className="bg-gray-100 border border-gray-200 rounded-xl p-4 shadow-sm">
              <div className="flex items-start justify-between mb-3">
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center text-blue-500 font-bold text-sm shadow-sm">SC</div>
                  <div>
                    <div className="flex items-center gap-2 flex-wrap">
                      <span className="font-bold text-gray-700">Sarah Chen</span>
                      <span className="bg-blue-100 text-blue-700 text-xs px-2 py-1 rounded shadow-sm">Wellness Warrior</span>
                      <span className="bg-yellow-400 text-yellow-900 text-xs px-2 py-1 rounded shadow-sm">Pinned</span>
                    </div>
                    <p className="text-sm text-gray-600">2m ago • Success Stories</p>
                  </div>
                </div>
                <button className="text-gray-400 hover:text-gray-600 p-1">
                  <span className="text-xl">⋯</span>
                </button>
              </div>
              <h4 className="font-bold text-gray-700 mb-2">Just hit my 30-day streak! 🎉</h4>
              <p className="text-gray-600">I can't believe I've been consistently tracking my calories and mood for 30 days straight! The KawKaw Track app has...</p>
              <div className="flex items-center gap-4 mt-3 text-sm text-gray-600">
                <button className="flex items-center gap-1 hover:text-blue-600">
                  <Heart className="w-4 h-4" />
                  24 likes
                </button>
                <button className="hover:text-blue-600">5 comments</button>
                <button className="hover:text-blue-600">Share</button>
              </div>
            </div>

            {/* Regular Posts */}
            <div className="bg-white border border-gray-200 rounded-xl p-4 hover:shadow-md transition-shadow shadow-sm">
              <div className="flex items-start justify-between mb-3">
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 bg-green-100 rounded-full flex items-center justify-center text-green-500 font-bold text-sm shadow-sm">JD</div>
                  <div>
                    <div className="flex items-center gap-2 flex-wrap">
                      <span className="font-bold text-gray-700">John Davis</span>
                      <span className="bg-green-100 text-green-700 text-xs px-2 py-1 rounded shadow-sm">Fitness Enthusiast</span>
                    </div>
                    <p className="text-sm text-gray-600">1h ago • Exercise & Activities</p>
                  </div>
                </div>
                <button className="text-gray-400 hover:text-gray-600 p-1">
                  <span className="text-xl">⋯</span>
                </button>
              </div>
              <h4 className="font-bold text-gray-700 mb-2">New personal record on today's run! 🏃‍♂️</h4>
              <p className="text-gray-600">Beat my 5K time by 2 minutes today! The weather was perfect and I felt amazing. Who else is training for a spring race?</p>
              <div className="flex items-center gap-4 mt-3 text-sm text-gray-600">
                <button className="flex items-center gap-1 hover:text-blue-600">
                  <Heart className="w-4 h-4" />
                  18 likes
                </button>
                <button className="hover:text-blue-600">12 comments</button>
                <button className="hover:text-blue-600">Share</button>
              </div>
            </div>

            <div className="bg-white border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow shadow-sm">
              <div className="flex items-start justify-between mb-3">
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 bg-purple-100 rounded-full flex items-center justify-center text-purple-500 font-bold text-sm shadow-sm">MM</div>
                  <div>
                    <div className="flex items-center gap-2 flex-wrap">
                      <span className="font-bold text-gray-700">Maria Martinez</span>
                      <span className="bg-purple-100 text-purple-700 text-xs px-2 py-1 rounded shadow-sm">Nutrition Expert</span>
                    </div>
                    <p className="text-sm text-gray-600">3h ago • Nutrition</p>
                  </div>
                </div>
                <button className="text-gray-400 hover:text-gray-600 p-1">
                  <span className="text-xl">⋯</span>
                </button>
              </div>
              <h4 className="font-bold text-gray-700 mb-2">Meal prep Sunday! 🥗</h4>
              <p className="text-gray-600">Just finished prepping my meals for the week. Quinoa bowls with roasted vegetables and grilled chicken. So much easier to stay on track when everything is ready!</p>
              <div className="flex items-center gap-4 mt-3 text-sm text-gray-600">
                <button className="flex items-center gap-1 hover:text-blue-600">
                  <Heart className="w-4 h-4" />
                  31 likes
                </button>
                <button className="hover:text-blue-600">8 comments</button>
                <button className="hover:text-blue-600">Share</button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default CommunityForumCard;