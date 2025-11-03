import React, { useState } from 'react';
import {
  Settings, User, Bell, Shield, Palette, Monitor, Moon, Sun,
  MessageCircle, Phone, Mail, Send, Facebook, Twitter, Instagram,
  Linkedin, Youtube, Github, Globe, Camera, Edit3, Save, X,
  ChevronRight, ToggleLeft, Volume2, VolumeX, Smartphone, Laptop,
  HelpCircle, FileText, Lock, Eye, EyeOff, Download, Upload,
  CreditCard, Trash2, Plus, Check, AlertTriangle, Info
} from 'lucide-react';
import { formatTime } from '../utils/dateUtils';

const SettingsPage = () => {
  // Main navigation state
  const [activeTab, setActiveTab] = useState('dashboard');
  
  // Dashboard Controls state
  const [theme, setTheme] = useState('light');
  const [notifications, setNotifications] = useState({
    push: true,
    email: true,
    sms: false,
    wellness: true,
    meals: true,
    rewards: false
  });
  const [preferences, setPreferences] = useState({
    language: 'en',
    timezone: 'UTC-5',
    units: 'metric',
    autoSync: true,
    dataSharing: false
  });

  // Customer Support state
  const [supportForm, setSupportForm] = useState({
    name: '',
    email: '',
    subject: '',
    message: '',
    priority: 'medium'
  });
  const [chatMessages, setChatMessages] = useState([
    { id: 1, sender: 'support', message: 'Hello! How can I help you today?', time: '10:30 AM' },
    { id: 2, sender: 'user', message: 'I have a question about my meal tracking', time: '10:32 AM' },
    { id: 3, sender: 'support', message: 'I\'d be happy to help with that! What specific issue are you experiencing?', time: '10:33 AM' }
  ]);
  const [newMessage, setNewMessage] = useState('');

  // Account Settings state
  const [profile, setProfile] = useState({
    name: 'John Doe',
    email: 'john.doe@example.com',
    phone: '+1 (555) 123-4567',
    bio: 'Health enthusiast focused on wellness and nutrition',
    avatar: null
  });
  const [isEditing, setIsEditing] = useState(false);

  // Social Media Links
  const [socialLinks, setSocialLinks] = useState({
    facebook: 'https://facebook.com/yourprofile',
    twitter: 'https://twitter.com/yourprofile',
    instagram: 'https://instagram.com/yourprofile',
    linkedin: 'https://linkedin.com/in/yourprofile',
    youtube: 'https://youtube.com/c/yourprofile',
    github: 'https://github.com/yourprofile'
  });

  // Privacy & Security state
  const [privacy, setPrivacy] = useState({
    profileVisibility: 'friends',
    dataCollection: true,
    analytics: false,
    twoFactor: false,
    loginAlerts: true
  });

  // Navigation tabs
  const tabs = [
    { id: 'dashboard', label: 'Dashboard Controls', icon: Monitor },
    { id: 'account', label: 'Account Settings', icon: User },
    { id: 'support', label: 'Customer Support', icon: MessageCircle },
    { id: 'social', label: 'Social Media', icon: Globe },
    { id: 'privacy', label: 'Privacy & Security', icon: Shield },
    { id: 'notifications', label: 'Notifications', icon: Bell }
  ];

  // Helper functions
  const handleNotificationToggle = (key) => {
    setNotifications(prev => ({ ...prev, [key]: !prev[key] }));
  };

  const handlePreferenceChange = (key, value) => {
    setPreferences(prev => ({ ...prev, [key]: value }));
  };

  const handleSupportFormSubmit = (e) => {
    e.preventDefault();
    console.log('Support form submitted:', supportForm);
    // Reset form
    setSupportForm({ name: '', email: '', subject: '', message: '', priority: 'medium' });
    alert('Support ticket submitted successfully!');
  };

  const handleSendMessage = () => {
    if (newMessage.trim()) {
      const message = {
        id: chatMessages.length + 1,
        sender: 'user',
        message: newMessage,
        time: formatTime(new Date())
      };
      setChatMessages([...chatMessages, message]);
      setNewMessage('');
      
      // Simulate support response
      setTimeout(() => {
        const response = {
          id: chatMessages.length + 2,
          sender: 'support',
          message: 'Thank you for your message. I\'m looking into this for you.',
          time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
        };
        setChatMessages(prev => [...prev, response]);
      }, 2000);
    }
  };

  const handleProfileSave = () => {
    setIsEditing(false);
    alert('Profile updated successfully!');
  };

  const handleSocialLinkUpdate = (platform, url) => {
    setSocialLinks(prev => ({ ...prev, [platform]: url }));
  };

  // Render Dashboard Controls
  const renderDashboardControls = () => (
    <div className="space-y-6">
      {/* Theme Settings */}
      <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
        <div className="flex items-center gap-3 mb-4">
          <Palette className="w-5 h-5 text-orange-500" />
          <h3 className="text-lg font-semibold text-gray-700">Theme & Appearance</h3>
        </div>
        <div className="grid grid-cols-3 gap-3">
          {[
            { id: 'light', label: 'Light', icon: Sun },
            { id: 'dark', label: 'Dark', icon: Moon },
            { id: 'auto', label: 'Auto', icon: Monitor }
          ].map(({ id, label, icon: Icon }) => (
            <button
              key={id}
              onClick={() => setTheme(id)}
              className={`p-4 rounded-lg border-2 transition-all ${
                theme === id
                  ? 'border-orange-500 bg-orange-50 text-orange-700'
                  : 'border-gray-200 hover:border-gray-300'
              }`}
            >
              <Icon className="w-6 h-6 mx-auto mb-2" />
              <span className="text-sm font-medium">{label}</span>
            </button>
          ))}
        </div>
      </div>

      {/* Notification Preferences */}
      <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
        <div className="flex items-center gap-3 mb-4">
          <Bell className="w-5 h-5 text-gray-500" />
          <h3 className="text-lg font-semibold text-gray-700">Notification Preferences</h3>
        </div>
        <div className="space-y-4">
          {Object.entries(notifications).map(([key, value]) => (
            <div key={key} className="flex items-center justify-between">
              <div>
                <span className="text-sm font-medium text-gray-700 capitalize">
                  {key.replace(/([A-Z])/g, ' $1').trim()}
                </span>
                <p className="text-xs text-gray-500">
                  {key === 'push' && 'Receive push notifications on your device'}
                  {key === 'email' && 'Get updates via email'}
                  {key === 'sms' && 'Receive SMS notifications'}
                  {key === 'wellness' && 'Wellness and health reminders'}
                  {key === 'meals' && 'Meal tracking and nutrition alerts'}
                  {key === 'rewards' && 'Rewards and achievement notifications'}
                </p>
              </div>
              <button
                onClick={() => handleNotificationToggle(key)}
                className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors ${
                  value ? 'bg-orange-500' : 'bg-gray-200'
                }`}
              >
                <span
                  className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
                    value ? 'translate-x-6' : 'translate-x-1'
                  }`}
                />
              </button>
            </div>
          ))}
        </div>
      </div>

      {/* General Preferences */}
      <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
        <div className="flex items-center gap-3 mb-4">
          <Settings className="w-5 h-5 text-gray-500" />
          <h3 className="text-lg font-semibold text-gray-700">General Preferences</h3>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Language</label>
            <select
              value={preferences.language}
              onChange={(e) => handlePreferenceChange('language', e.target.value)}
              className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-orange-500"
            >
              <option value="en">English</option>
              <option value="es">Spanish</option>
              <option value="fr">French</option>
              <option value="de">German</option>
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Timezone</label>
            <select
              value={preferences.timezone}
              onChange={(e) => handlePreferenceChange('timezone', e.target.value)}
              className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-orange-500"
            >
              <option value="UTC-5">Eastern Time (UTC-5)</option>
              <option value="UTC-6">Central Time (UTC-6)</option>
              <option value="UTC-7">Mountain Time (UTC-7)</option>
              <option value="UTC-8">Pacific Time (UTC-8)</option>
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Units</label>
            <select
              value={preferences.units}
              onChange={(e) => handlePreferenceChange('units', e.target.value)}
              className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-orange-500"
            >
              <option value="metric">Metric (kg, cm)</option>
              <option value="imperial">Imperial (lbs, ft)</option>
            </select>
          </div>
          <div className="flex items-center justify-between">
            <div>
              <span className="text-sm font-medium text-gray-700">Auto Sync</span>
              <p className="text-xs text-gray-500">Automatically sync data across devices</p>
            </div>
            <button
              onClick={() => handlePreferenceChange('autoSync', !preferences.autoSync)}
              className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors ${
                preferences.autoSync ? 'bg-orange-500' : 'bg-gray-200'
              }`}
            >
              <span
                className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
                  preferences.autoSync ? 'translate-x-6' : 'translate-x-1'
                }`}
              />
            </button>
          </div>
        </div>
      </div>
    </div>
  );

  // Render Customer Support
  const renderCustomerSupport = () => (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
      {/* Contact Form */}
      <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
        <div className="flex items-center gap-3 mb-4">
          <Mail className="w-5 h-5 text-gray-500" />
          <h3 className="text-lg font-semibold text-gray-700">Contact Support</h3>
        </div>
        <form onSubmit={handleSupportFormSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Name</label>
            <input
              type="text"
              value={supportForm.name}
              onChange={(e) => setSupportForm({...supportForm, name: e.target.value})}
              className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
              required
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Email</label>
            <input
              type="email"
              value={supportForm.email}
              onChange={(e) => setSupportForm({...supportForm, email: e.target.value})}
              className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
              required
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Priority</label>
            <select
              value={supportForm.priority}
              onChange={(e) => setSupportForm({...supportForm, priority: e.target.value})}
              className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
            >
              <option value="low">Low</option>
              <option value="medium">Medium</option>
              <option value="high">High</option>
              <option value="urgent">Urgent</option>
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Subject</label>
            <input
              type="text"
              value={supportForm.subject}
              onChange={(e) => setSupportForm({...supportForm, subject: e.target.value})}
              className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
              required
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Message</label>
            <textarea
              value={supportForm.message}
              onChange={(e) => setSupportForm({...supportForm, message: e.target.value})}
              rows={4}
              className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
              required
            />
          </div>
          <button
            type="submit"
            className="w-full bg-gray-600 text-white py-3 px-4 rounded-lg hover:bg-gray-700 transition-colors flex items-center justify-center gap-2"
          >
            <Send className="w-4 h-4" />
            Submit Ticket
          </button>
        </form>
      </div>

      {/* Live Chat */}
      <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
        <div className="flex items-center gap-3 mb-4">
          <MessageCircle className="w-5 h-5 text-gray-500" />
          <h3 className="text-lg font-semibold text-gray-700">Live Chat</h3>
          <span className="ml-auto bg-green-100 text-green-800 text-xs px-2 py-1 rounded-full">Online</span>
        </div>
        
        {/* Chat Messages */}
        <div className="h-64 overflow-y-auto border border-gray-200 rounded-lg p-4 mb-4 space-y-3">
          {chatMessages.map((msg) => (
            <div
              key={msg.id}
              className={`flex ${msg.sender === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div
                className={`max-w-xs px-3 py-2 rounded-lg ${
                  msg.sender === 'user'
                    ? 'bg-gray-600 text-white'
                    : 'bg-gray-100 text-gray-900'
                }`}
              >
                <p className="text-sm">{msg.message}</p>
                <p className={`text-xs mt-1 ${
                  msg.sender === 'user' ? 'text-gray-200' : 'text-gray-500'
                }`}>
                  {msg.time}
                </p>
              </div>
            </div>
          ))}
        </div>

        {/* Chat Input */}
        <div className="flex gap-2">
          <input
            type="text"
            value={newMessage}
            onChange={(e) => setNewMessage(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
            placeholder="Type your message..."
            className="flex-1 p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-green-500"
          />
          <button
            onClick={handleSendMessage}
            className="bg-gray-600 text-white p-3 rounded-lg hover:bg-gray-700 transition-colors"
          >
            <Send className="w-4 h-4" />
          </button>
        </div>

        {/* Quick Actions */}
        <div className="mt-4 pt-4 border-t border-gray-200">
          <p className="text-sm font-medium text-gray-700 mb-2">Quick Actions</p>
          <div className="flex flex-wrap gap-2">
            {[
              'Account Issues',
              'Billing Questions',
              'Technical Support',
              'Feature Request'
            ].map((action) => (
              <button
                key={action}
                onClick={() => setNewMessage(action)}
                className="text-xs bg-gray-100 text-gray-700 px-3 py-1 rounded-full hover:bg-gray-200 transition-colors"
              >
                {action}
              </button>
            ))}
          </div>
        </div>
      </div>
    </div>
  );

  // Render Social Media
  const renderSocialMedia = () => (
    <div className="space-y-6">
      {/* Social Media Links */}
      <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
        <div className="flex items-center gap-3 mb-4">
          <Globe className="w-5 h-5 text-gray-500" />
          <h3 className="text-lg font-semibold text-gray-700">Social Media Links</h3>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {[
            { platform: 'facebook', icon: Facebook, color: 'text-blue-600', label: 'Facebook' },
            { platform: 'twitter', icon: Twitter, color: 'text-blue-400', label: 'Twitter' },
            { platform: 'instagram', icon: Instagram, color: 'text-pink-500', label: 'Instagram' },
            { platform: 'linkedin', icon: Linkedin, color: 'text-blue-700', label: 'LinkedIn' },
            { platform: 'youtube', icon: Youtube, color: 'text-red-500', label: 'YouTube' },
            { platform: 'github', icon: Github, color: 'text-gray-800', label: 'GitHub' }
          ].map(({ platform, icon: Icon, color, label }) => (
            <div key={platform} className="flex items-center gap-3">
              <Icon className={`w-5 h-5 ${color}`} />
              <div className="flex-1">
                <label className="block text-sm font-medium text-gray-700 mb-1">{label}</label>
                <input
                  type="url"
                  value={socialLinks[platform]}
                  onChange={(e) => handleSocialLinkUpdate(platform, e.target.value)}
                  placeholder={`Your ${label} profile URL`}
                  className="w-full p-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-purple-500"
                />
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Sharing Preferences */}
      <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
        <div className="flex items-center gap-3 mb-4">
          <Send className="w-5 h-5 text-gray-500" />
          <h3 className="text-lg font-semibold text-gray-700">Sharing Preferences</h3>
        </div>
        <div className="space-y-4">
          {[
            { key: 'achievements', label: 'Share Achievements', desc: 'Automatically share wellness milestones' },
            { key: 'workouts', label: 'Share Workouts', desc: 'Post workout summaries to social media' },
            { key: 'meals', label: 'Share Meals', desc: 'Share healthy meal photos and recipes' },
            { key: 'progress', label: 'Share Progress', desc: 'Share weight and fitness progress updates' }
          ].map(({ key, label, desc }) => (
            <div key={key} className="flex items-center justify-between">
              <div>
                <span className="text-sm font-medium text-gray-700">{label}</span>
                <p className="text-xs text-gray-500">{desc}</p>
              </div>
              <button
                className="relative inline-flex h-6 w-11 items-center rounded-full bg-gray-200 transition-colors hover:bg-gray-300"
              >
                <span className="inline-block h-4 w-4 transform rounded-full bg-white transition-transform translate-x-1" />
              </button>
            </div>
          ))}
        </div>
      </div>
    </div>
  );

  // Render Account Settings
  const renderAccountSettings = () => (
    <div className="space-y-6">
      {/* Profile Information */}
      <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
        <div className="flex items-center justify-between mb-4">
          <div className="flex items-center gap-3">
            <User className="w-5 h-5 text-gray-500" />
            <h3 className="text-lg font-semibold text-gray-700">Profile Information</h3>
          </div>
          <button
            onClick={() => setIsEditing(!isEditing)}
            className="flex items-center gap-2 text-gray-600 hover:text-gray-700"
          >
            {isEditing ? <X className="w-4 h-4" /> : <Edit3 className="w-4 h-4" />}
            {isEditing ? 'Cancel' : 'Edit'}
          </button>
        </div>

        <div className="flex items-start gap-6">
          {/* Avatar */}
          <div className="flex-shrink-0">
            <div className="w-20 h-20 bg-gray-200 rounded-full flex items-center justify-center">
              {profile.avatar ? (
                <img src={profile.avatar} alt="Profile" className="w-20 h-20 rounded-full object-cover" />
              ) : (
                <User className="w-8 h-8 text-gray-400" />
              )}
            </div>
            {isEditing && (
              <button className="mt-2 text-xs text-gray-600 hover:text-gray-700 flex items-center gap-1">
                <Camera className="w-3 h-3" />
                Change Photo
              </button>
            )}
          </div>

          {/* Profile Fields */}
          <div className="flex-1 grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Full Name</label>
              {isEditing ? (
                <input
                  type="text"
                  value={profile.name}
                  onChange={(e) => setProfile({...profile, name: e.target.value})}
                  className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
                />
              ) : (
                <p className="text-gray-700">{profile.name}</p>
              )}
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Email</label>
              {isEditing ? (
                <input
                  type="email"
                  value={profile.email}
                  onChange={(e) => setProfile({...profile, email: e.target.value})}
                  className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-gray-500 focus:border-gray-500"
                />
              ) : (
                <p className="text-gray-700">{profile.email}</p>
              )}
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Phone</label>
              {isEditing ? (
                <input
                  type="tel"
                  value={profile.phone}
                  onChange={(e) => setProfile({...profile, phone: e.target.value})}
                  className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-gray-500 focus:border-gray-500"
                />
              ) : (
                <p className="text-gray-700">{profile.phone}</p>
              )}
            </div>
            <div className="md:col-span-2">
              <label className="block text-sm font-medium text-gray-700 mb-2">Bio</label>
              {isEditing ? (
                <textarea
                  value={profile.bio}
                  onChange={(e) => setProfile({...profile, bio: e.target.value})}
                  rows={3}
                  className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-gray-500 focus:border-gray-500"
                />
              ) : (
                <p className="text-gray-700">{profile.bio}</p>
              )}
            </div>
          </div>
        </div>

        {isEditing && (
          <div className="mt-6 flex gap-3">
            <button
              onClick={handleProfileSave}
              className="bg-gray-600 text-white px-4 py-2 rounded-lg hover:bg-gray-700 transition-colors flex items-center gap-2"
            >
              <Save className="w-4 h-4" />
              Save Changes
            </button>
            <button
              onClick={() => setIsEditing(false)}
              className="bg-gray-200 text-gray-700 px-4 py-2 rounded-lg hover:bg-gray-300 transition-colors"
            >
              Cancel
            </button>
          </div>
        )}
      </div>

      {/* Account Actions */}
      <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
        <h3 className="text-lg font-semibold text-gray-700 mb-4">Account Actions</h3>
        <div className="space-y-3">
          <button className="w-full text-left p-3 rounded-lg border border-gray-200 hover:bg-gray-50 transition-colors flex items-center justify-between">
            <div className="flex items-center gap-3">
              <Download className="w-4 h-4 text-gray-500" />
              <span className="text-sm font-medium">Export Data</span>
            </div>
            <ChevronRight className="w-4 h-4 text-gray-400" />
          </button>
          <button className="w-full text-left p-3 rounded-lg border border-gray-200 hover:bg-gray-50 transition-colors flex items-center justify-between">
            <div className="flex items-center gap-3">
              <Upload className="w-4 h-4 text-gray-500" />
              <span className="text-sm font-medium">Import Data</span>
            </div>
            <ChevronRight className="w-4 h-4 text-gray-400" />
          </button>
          <button className="w-full text-left p-3 rounded-lg border border-red-200 hover:bg-red-50 transition-colors flex items-center justify-between text-red-600">
            <div className="flex items-center gap-3">
              <Trash2 className="w-4 h-4" />
              <span className="text-sm font-medium">Delete Account</span>
            </div>
            <ChevronRight className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  );

  // Render Privacy & Security
  const renderPrivacySecurity = () => (
    <div className="space-y-6">
      {/* Privacy Settings */}
      <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
        <div className="flex items-center gap-3 mb-4">
          <Eye className="w-5 h-5 text-gray-500" />
          <h3 className="text-lg font-semibold text-gray-700">Privacy Settings</h3>
        </div>
        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Profile Visibility</label>
            <select
              value={privacy.profileVisibility}
              onChange={(e) => setPrivacy({...privacy, profileVisibility: e.target.value})}
              className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-purple-500"
            >
              <option value="public">Public</option>
              <option value="friends">Friends Only</option>
              <option value="private">Private</option>
            </select>
          </div>
          {[
            { key: 'dataCollection', label: 'Data Collection', desc: 'Allow collection of usage data for improvements' },
            { key: 'analytics', label: 'Analytics', desc: 'Share anonymous analytics data' }
          ].map(({ key, label, desc }) => (
            <div key={key} className="flex items-center justify-between">
              <div>
                <span className="text-sm font-medium text-gray-900">{label}</span>
                <p className="text-xs text-gray-500">{desc}</p>
              </div>
              <button
                onClick={() => setPrivacy({...privacy, [key]: !privacy[key]})}
                className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors ${
                  privacy[key] ? 'bg-purple-500' : 'bg-gray-200'
                }`}
              >
                <span
                  className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
                    privacy[key] ? 'translate-x-6' : 'translate-x-1'
                  }`}
                />
              </button>
            </div>
          ))}
        </div>
      </div>

      {/* Security Settings */}
        <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
          <div className="flex items-center gap-3 mb-4">
            <Lock className="w-5 h-5 text-gray-500" />
            <h3 className="text-lg font-semibold text-gray-700">Security Settings</h3>
          </div>
          <div className="space-y-4">
            <button className="w-full text-left p-3 rounded-lg border border-gray-200 hover:bg-gray-50 transition-colors flex items-center justify-between">
              <div className="flex items-center gap-3">
                <Lock className="w-4 h-4 text-gray-500" />
                <span className="text-sm font-medium">Change Password</span>
              </div>
            <ChevronRight className="w-4 h-4 text-gray-400" />
          </button>
          
          {[
            { key: 'twoFactor', label: 'Two-Factor Authentication', desc: 'Add an extra layer of security' },
            { key: 'loginAlerts', label: 'Login Alerts', desc: 'Get notified of new login attempts' }
          ].map(({ key, label, desc }) => (
            <div key={key} className="flex items-center justify-between">
              <div>
                <span className="text-sm font-medium text-gray-700">{label}</span>
                <p className="text-xs text-gray-500">{desc}</p>
              </div>
              <button
                onClick={() => setPrivacy({...privacy, [key]: !privacy[key]})}
                className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors ${
                  privacy[key] ? 'bg-gray-600' : 'bg-gray-200'
                }`}
              >
                <span
                  className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
                    privacy[key] ? 'translate-x-6' : 'translate-x-1'
                  }`}
                />
              </button>
            </div>
          ))}
        </div>
      </div>
    </div>
  );

  // Main render function
  const renderActiveTab = () => {
    switch (activeTab) {
      case 'dashboard':
        return renderDashboardControls();
      case 'account':
        return renderAccountSettings();
      case 'support':
        return renderCustomerSupport();
      case 'social':
        return renderSocialMedia();
      case 'privacy':
        return renderPrivacySecurity();
      case 'notifications':
        return renderDashboardControls(); // Reuse notifications section
      default:
        return renderDashboardControls();
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Settings</h1>
        <p className="text-gray-600">Manage your account, preferences, and dashboard controls</p>
      </div>

      {/* Navigation Tabs */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-100 mb-6">
        <div className="flex overflow-x-auto">
          {tabs.map(({ id, label, icon: Icon }) => (
            <button
              key={id}
              onClick={() => setActiveTab(id)}
              className={`flex items-center gap-3 px-6 py-4 text-sm font-medium whitespace-nowrap transition-colors ${
                activeTab === id
                  ? 'text-orange-600 border-b-2 border-orange-500 bg-orange-50'
                  : 'text-gray-600 hover:text-gray-900 hover:bg-gray-50'
              }`}
            >
              <Icon className="w-4 h-4" />
              {label}
            </button>
          ))}
        </div>
      </div>

      {/* Content */}
      <div className="mb-8">
        {renderActiveTab()}
      </div>
    </div>
  );
};

export default SettingsPage;