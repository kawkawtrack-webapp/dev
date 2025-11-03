import React, { useState, useEffect, useRef } from 'react';
import {
  MessageCircle, Ticket, Mail, HelpCircle, BookOpen, Users, Search,
  Send, Paperclip, Phone, Clock, CheckCircle, AlertCircle, Star,
  Filter, Download, Eye, Edit, Trash2, Plus, ArrowRight, ThumbsUp,
  ThumbsDown, User, Calendar, Tag, TrendingUp, BarChart3, PieChart,
  MessageSquare, FileText, Settings, Bell, Shield, Zap, Heart,
  Award, Target, Globe, Smartphone, Laptop, Headphones, Coffee
} from 'lucide-react';
import { formatTimestamp, formatDate, formatTime } from "../utils/dateUtils";

const CustomerSupportPage = () => {
  // Main navigation state
  const [activeTab, setActiveTab] = useState('live-chat');
  
  // Live Chat state
  const [chatMessages, setChatMessages] = useState([
    {
      id: 1,
      sender: 'support',
      name: 'Sarah Johnson',
      message: 'Hello! How can I help you today?',
      timestamp: '2024-01-15 10:30 AM',
      avatar: '👩‍💼'
    },
    {
      id: 2,
      sender: 'user',
      name: 'You',
      message: 'I\'m having trouble with my meal tracking feature.',
      timestamp: '2024-01-15 10:31 AM',
      avatar: '👤'
    },
    {
      id: 3,
      sender: 'support',
      name: 'Sarah Johnson',
      message: 'I\'d be happy to help you with that! Can you tell me what specific issue you\'re experiencing?',
      timestamp: '2024-01-15 10:32 AM',
      avatar: '👩‍💼'
    }
  ]);
  const [newMessage, setNewMessage] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const chatEndRef = useRef(null);

  // Support Tickets state
  const [tickets, setTickets] = useState([
    {
      id: 'TKT-001',
      title: 'Unable to sync nutrition data',
      status: 'open',
      priority: 'high',
      category: 'Technical',
      created: '2024-01-15',
      lastUpdate: '2024-01-15',
      assignee: 'Mike Chen',
      description: 'The nutrition tracking feature is not syncing properly with my fitness tracker.'
    },
    {
      id: 'TKT-002',
      title: 'Recipe suggestions not working',
      status: 'in-progress',
      priority: 'medium',
      category: 'Feature',
      created: '2024-01-14',
      lastUpdate: '2024-01-15',
      assignee: 'Lisa Park',
      description: 'I\'m not receiving personalized recipe suggestions based on my dietary preferences.'
    },
    {
      id: 'TKT-003',
      title: 'Account billing question',
      status: 'resolved',
      priority: 'low',
      category: 'Billing',
      created: '2024-01-13',
      lastUpdate: '2024-01-14',
      assignee: 'David Wilson',
      description: 'Question about premium subscription charges.'
    }
  ]);
  const [showNewTicket, setShowNewTicket] = useState(false);
  const [newTicket, setNewTicket] = useState({
    title: '',
    category: '',
    priority: 'medium',
    description: ''
  });

  // Contact Form state
  const [contactForm, setContactForm] = useState({
    name: '',
    email: '',
    subject: '',
    category: '',
    message: '',
    priority: 'medium',
    attachments: []
  });
  const [formSubmitted, setFormSubmitted] = useState(false);

  // FAQ state
  const [faqSearch, setFaqSearch] = useState('');
  const [selectedFaqCategory, setSelectedFaqCategory] = useState('all');
  const [faqs] = useState([
    {
      id: 1,
      question: 'How do I track my daily nutrition intake?',
      answer: 'You can track your nutrition by using our meal scanner feature or manually logging your meals in the nutrition tracker.',
      category: 'nutrition',
      helpful: 45,
      notHelpful: 3,
      tags: ['nutrition', 'tracking', 'meals']
    },
    {
      id: 2,
      question: 'Can I sync data from my fitness tracker?',
      answer: 'Yes! We support integration with most popular fitness trackers including Fitbit, Apple Watch, and Garmin devices.',
      category: 'integration',
      helpful: 38,
      notHelpful: 2,
      tags: ['sync', 'fitness', 'devices']
    },
    {
      id: 3,
      question: 'How do I cancel my subscription?',
      answer: 'You can cancel your subscription anytime from the Settings > Account > Subscription page.',
      category: 'billing',
      helpful: 22,
      notHelpful: 1,
      tags: ['subscription', 'billing', 'cancel']
    },
    {
      id: 4,
      question: 'Are my health data secure?',
      answer: 'Absolutely! We use enterprise-grade encryption and comply with HIPAA standards to protect your health information.',
      category: 'privacy',
      helpful: 67,
      notHelpful: 0,
      tags: ['security', 'privacy', 'data']
    }
  ]);

  // Help Center state
  const [helpArticles] = useState([
    {
      id: 1,
      title: 'Getting Started Guide',
      category: 'basics',
      readTime: '5 min',
      views: 1250,
      rating: 4.8,
      lastUpdated: '2024-01-10',
      content: 'Complete guide to setting up your account and getting started with nutrition tracking.'
    },
    {
      id: 2,
      title: 'Advanced Meal Planning',
      category: 'features',
      readTime: '8 min',
      views: 890,
      rating: 4.6,
      lastUpdated: '2024-01-08',
      content: 'Learn how to create personalized meal plans and optimize your nutrition goals.'
    },
    {
      id: 3,
      title: 'Troubleshooting Common Issues',
      category: 'troubleshooting',
      readTime: '6 min',
      views: 2100,
      rating: 4.7,
      lastUpdated: '2024-01-12',
      content: 'Solutions to the most common problems users encounter.'
    }
  ]);

  // Community Forum state
  const [forumPosts] = useState([
    {
      id: 1,
      title: 'Best practices for meal prep?',
      author: 'HealthyEater23',
      category: 'Tips & Tricks',
      replies: 15,
      views: 234,
      lastActivity: '2 hours ago',
      solved: false,
      likes: 8
    },
    {
      id: 2,
      title: 'How to track macros effectively',
      author: 'FitnessGuru',
      category: 'Nutrition',
      replies: 23,
      views: 456,
      lastActivity: '4 hours ago',
      solved: true,
      likes: 12
    },
    {
      id: 3,
      title: 'Integration with MyFitnessPal',
      author: 'TechUser',
      category: 'Integrations',
      replies: 7,
      views: 123,
      lastActivity: '1 day ago',
      solved: false,
      likes: 5
    }
  ]);

  // Support Analytics state (admin view)
  const [analyticsData] = useState({
    totalTickets: 156,
    openTickets: 23,
    resolvedTickets: 133,
    avgResponseTime: '2.4 hours',
    customerSatisfaction: 4.6,
    chatSessions: 89,
    faqViews: 1250,
    topIssues: [
      { issue: 'Sync Problems', count: 34 },
      { issue: 'Account Issues', count: 28 },
      { issue: 'Feature Requests', count: 22 },
      { issue: 'Billing Questions', count: 18 }
    ]
  });

  // Auto-scroll chat to bottom
  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [chatMessages]);

  // Handle chat message send
  const handleSendMessage = () => {
    if (newMessage.trim()) {
      const message = {
        id: chatMessages.length + 1,
        sender: 'user',
        name: 'You',
        message: newMessage,
        timestamp: new Date().toLocaleString(),
        avatar: '👤'
      };
      setChatMessages([...chatMessages, message]);
      setNewMessage('');
      
      // Simulate typing indicator
      setIsTyping(true);
      setTimeout(() => {
        setIsTyping(false);
        const response = {
          id: chatMessages.length + 2,
          sender: 'support',
          name: 'Sarah Johnson',
          message: 'Thank you for that information. Let me help you resolve this issue.',
          timestamp: new Date().toLocaleString(),
          avatar: '👩‍💼'
        };
        setChatMessages(prev => [...prev, response]);
      }, 2000);
    }
  };

  // Handle ticket creation
  const handleCreateTicket = () => {
    if (newTicket.title && newTicket.description) {
      const ticket = {
        id: `TKT-${String(tickets.length + 1).padStart(3, '0')}`,
        ...newTicket,
        status: 'open',
        created: new Date().toISOString().split('T')[0],
        lastUpdate: new Date().toISOString().split('T')[0],
        assignee: 'Auto-assigned'
      };
      setTickets([ticket, ...tickets]);
      setNewTicket({ title: '', category: '', priority: 'medium', description: '' });
      setShowNewTicket(false);
    }
  };

  // Handle contact form submission
  const handleContactSubmit = (e) => {
    e.preventDefault();
    setFormSubmitted(true);
    setTimeout(() => {
      setFormSubmitted(false);
      setContactForm({
        name: '',
        email: '',
        subject: '',
        category: '',
        message: '',
        priority: 'medium',
        attachments: []
      });
    }, 3000);
  };

  // Filter FAQs
  const filteredFaqs = faqs.filter(faq => {
    const matchesSearch = faq.question.toLowerCase().includes(faqSearch.toLowerCase()) ||
                         faq.answer.toLowerCase().includes(faqSearch.toLowerCase());
    const matchesCategory = selectedFaqCategory === 'all' || faq.category === selectedFaqCategory;
    return matchesSearch && matchesCategory;
  });

  // Get status color
  const getStatusColor = (status) => {
    switch (status) {
      case 'open': return 'text-red-600 bg-red-100';
      case 'in-progress': return 'text-yellow-600 bg-yellow-100';
      case 'resolved': return 'text-green-600 bg-green-100';
      default: return 'text-gray-600 bg-gray-100';
    }
  };

  // Get priority color
  const getPriorityColor = (priority) => {
    switch (priority) {
      case 'high': return 'text-red-600 bg-red-100';
      case 'medium': return 'text-yellow-600 bg-yellow-100';
      case 'low': return 'text-green-600 bg-green-100';
      default: return 'text-gray-600 bg-gray-100';
    }
  };

  // Render Live Chat
  const renderLiveChat = () => (
    <div className="space-y-6">
      {/* Chat Header */}
      <div className="bg-white rounded-lg shadow-sm border p-6">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-4">
            <div className="w-12 h-12 bg-green-100 rounded-full flex items-center justify-center">
              <MessageCircle className="w-6 h-6 text-green-600" />
            </div>
            <div>
              <h2 className="text-xl font-semibold text-gray-900">Live Chat Support</h2>
              <p className="text-gray-600">Get instant help from our support team</p>
            </div>
          </div>
          <div className="flex items-center space-x-2">
            <div className="w-3 h-3 bg-green-500 rounded-full"></div>
            <span className="text-sm text-green-600 font-medium">Online</span>
          </div>
        </div>
      </div>

      {/* Chat Interface */}
      <div className="bg-white rounded-lg shadow-sm border">
        {/* Chat Messages */}
        <div className="h-96 overflow-y-auto p-4 space-y-4">
          {chatMessages.map((message) => (
            <div
              key={message.id}
              className={`flex ${message.sender === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div className={`flex items-start space-x-2 max-w-xs lg:max-w-md ${
                message.sender === 'user' ? 'flex-row-reverse space-x-reverse' : ''
              }`}>
                <div className="w-8 h-8 rounded-full bg-gray-200 flex items-center justify-center text-sm">
                  {message.avatar}
                </div>
                <div className={`rounded-lg p-3 ${
                  message.sender === 'user'
                    ? 'bg-blue-600 text-white'
                    : 'bg-gray-100 text-gray-900'
                }`}>
                  <p className="text-sm">{message.message}</p>
                  <p className={`text-xs mt-1 ${
                    message.sender === 'user' ? 'text-blue-200' : 'text-gray-500'
                  }`}>
                    {message.timestamp}
                  </p>
                </div>
              </div>
            </div>
          ))}
          
          {isTyping && (
            <div className="flex justify-start">
              <div className="flex items-start space-x-2 max-w-xs lg:max-w-md">
                <div className="w-8 h-8 rounded-full bg-gray-200 flex items-center justify-center text-sm">
                  👩‍💼
                </div>
                <div className="bg-gray-100 rounded-lg p-3">
                  <div className="flex space-x-1">
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                  </div>
                </div>
              </div>
            </div>
          )}
          <div ref={chatEndRef} />
        </div>

        {/* Chat Input */}
        <div className="border-t p-4">
          <div className="flex items-center space-x-2">
            <button className="p-2 text-gray-400 hover:text-gray-600">
              <Paperclip className="w-5 h-5" />
            </button>
            <input
              type="text"
              value={newMessage}
              onChange={(e) => setNewMessage(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
              placeholder="Type your message..."
              className="flex-1 border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
            <button
              onClick={handleSendMessage}
              className="bg-blue-600 text-white p-2 rounded-lg hover:bg-blue-700 transition-colors"
            >
              <Send className="w-5 h-5" />
            </button>
          </div>
        </div>
      </div>

      {/* Quick Actions */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <button className="bg-white border rounded-lg p-4 text-left hover:shadow-md transition-shadow">
          <Phone className="w-6 h-6 text-blue-600 mb-2" />
          <h3 className="font-medium text-gray-900">Call Support</h3>
          <p className="text-sm text-gray-600">+1 (555) 123-4567</p>
        </button>
        <button className="bg-white border rounded-lg p-4 text-left hover:shadow-md transition-shadow">
          <Mail className="w-6 h-6 text-green-600 mb-2" />
          <h3 className="font-medium text-gray-900">Email Support</h3>
          <p className="text-sm text-gray-600">support@kkt.com</p>
        </button>
        <button className="bg-white border rounded-lg p-4 text-left hover:shadow-md transition-shadow">
          <Clock className="w-6 h-6 text-purple-600 mb-2" />
          <h3 className="font-medium text-gray-900">Schedule Call</h3>
          <p className="text-sm text-gray-600">Book a time slot</p>
        </button>
      </div>
    </div>
  );

  // Render Support Tickets
  const renderSupportTickets = () => (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">Support Tickets</h2>
          <p className="text-gray-600">Track and manage your support requests</p>
        </div>
        <button
          onClick={() => setShowNewTicket(true)}
          className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 transition-colors flex items-center space-x-2"
        >
          <Plus className="w-4 h-4" />
          <span>New Ticket</span>
        </button>
      </div>

      {/* Tickets List */}
      <div className="space-y-4">
        {tickets.map((ticket) => (
          <div key={ticket.id} className="bg-white border rounded-lg p-6 hover:shadow-md transition-shadow">
            <div className="flex items-start justify-between">
              <div className="flex-1">
                <div className="flex items-center space-x-3 mb-2">
                  <h3 className="text-lg font-medium text-gray-900">{ticket.title}</h3>
                  <span className={`px-2 py-1 rounded-full text-xs font-medium ${getStatusColor(ticket.status)}`}>
                    {ticket.status}
                  </span>
                  <span className={`px-2 py-1 rounded-full text-xs font-medium ${getPriorityColor(ticket.priority)}`}>
                    {ticket.priority}
                  </span>
                </div>
                <p className="text-gray-600 mb-3">{ticket.description}</p>
                <div className="flex items-center space-x-4 text-sm text-gray-500">
                  <span>#{ticket.id}</span>
                  <span>{ticket.category}</span>
                  <span>Created: {ticket.created}</span>
                  <span>Assignee: {ticket.assignee}</span>
                </div>
              </div>
              <div className="flex items-center space-x-2">
                <button className="p-2 text-gray-400 hover:text-gray-600">
                  <Eye className="w-4 h-4" />
                </button>
                <button className="p-2 text-gray-400 hover:text-gray-600">
                  <Edit className="w-4 h-4" />
                </button>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* New Ticket Modal */}
      {showNewTicket && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-6 w-full max-w-md">
            <h3 className="text-lg font-semibold text-gray-900 mb-4">Create New Ticket</h3>
            <div className="space-y-4">
              <input
                type="text"
                placeholder="Ticket title"
                value={newTicket.title}
                onChange={(e) => setNewTicket({ ...newTicket, title: e.target.value })}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
              <select
                value={newTicket.category}
                onChange={(e) => setNewTicket({ ...newTicket, category: e.target.value })}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="">Select category</option>
                <option value="Technical">Technical</option>
                <option value="Feature">Feature Request</option>
                <option value="Billing">Billing</option>
                <option value="General">General</option>
              </select>
              <select
                value={newTicket.priority}
                onChange={(e) => setNewTicket({ ...newTicket, priority: e.target.value })}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="low">Low Priority</option>
                <option value="medium">Medium Priority</option>
                <option value="high">High Priority</option>
              </select>
              <textarea
                placeholder="Describe your issue..."
                value={newTicket.description}
                onChange={(e) => setNewTicket({ ...newTicket, description: e.target.value })}
                rows={4}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
              <div className="flex space-x-3">
                <button
                  onClick={handleCreateTicket}
                  className="flex-1 bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700 transition-colors"
                >
                  Create Ticket
                </button>
                <button
                  onClick={() => setShowNewTicket(false)}
                  className="flex-1 bg-gray-300 text-gray-700 py-2 rounded-lg hover:bg-gray-400 transition-colors"
                >
                  Cancel
                </button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );

  // Render Contact Form
  const renderContactForm = () => (
    <div className="max-w-2xl mx-auto">
      <div className="bg-white rounded-lg shadow-sm border p-8">
        <div className="text-center mb-8">
          <Mail className="w-12 h-12 text-blue-600 mx-auto mb-4" />
          <h2 className="text-2xl font-bold text-gray-900">Contact Support</h2>
          <p className="text-gray-600">Send us a message and we'll get back to you within 24 hours</p>
        </div>

        {formSubmitted ? (
          <div className="text-center py-8">
            <CheckCircle className="w-16 h-16 text-green-600 mx-auto mb-4" />
            <h3 className="text-xl font-semibold text-gray-900 mb-2">Message Sent!</h3>
            <p className="text-gray-600">Thank you for contacting us. We'll respond within 24 hours.</p>
          </div>
        ) : (
          <form onSubmit={handleContactSubmit} className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <input
                type="text"
                placeholder="Your Name"
                value={contactForm.name}
                onChange={(e) => setContactForm({ ...contactForm, name: e.target.value })}
                required
                className="border border-gray-300 rounded-lg px-4 py-3 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
              <input
                type="email"
                placeholder="Your Email"
                value={contactForm.email}
                onChange={(e) => setContactForm({ ...contactForm, email: e.target.value })}
                required
                className="border border-gray-300 rounded-lg px-4 py-3 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
            </div>
            
            <input
              type="text"
              placeholder="Subject"
              value={contactForm.subject}
              onChange={(e) => setContactForm({ ...contactForm, subject: e.target.value })}
              required
              className="w-full border border-gray-300 rounded-lg px-4 py-3 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <select
                value={contactForm.category}
                onChange={(e) => setContactForm({ ...contactForm, category: e.target.value })}
                required
                className="border border-gray-300 rounded-lg px-4 py-3 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="">Select Category</option>
                <option value="technical">Technical Support</option>
                <option value="billing">Billing Question</option>
                <option value="feature">Feature Request</option>
                <option value="general">General Inquiry</option>
              </select>
              
              <select
                value={contactForm.priority}
                onChange={(e) => setContactForm({ ...contactForm, priority: e.target.value })}
                className="border border-gray-300 rounded-lg px-4 py-3 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="low">Low Priority</option>
                <option value="medium">Medium Priority</option>
                <option value="high">High Priority</option>
              </select>
            </div>

            <textarea
              placeholder="Describe your issue or question in detail..."
              value={contactForm.message}
              onChange={(e) => setContactForm({ ...contactForm, message: e.target.value })}
              required
              rows={6}
              className="w-full border border-gray-300 rounded-lg px-4 py-3 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />

            <div className="border-2 border-dashed border-gray-300 rounded-lg p-6 text-center">
              <Paperclip className="w-8 h-8 text-gray-400 mx-auto mb-2" />
              <p className="text-gray-600">Drag and drop files here or click to browse</p>
              <p className="text-sm text-gray-500 mt-1">Max file size: 10MB</p>
            </div>

            <button
              type="submit"
              className="w-full bg-blue-600 text-white py-3 rounded-lg hover:bg-blue-700 transition-colors font-medium"
            >
              Send Message
            </button>
          </form>
        )}
      </div>
    </div>
  );

  // Render FAQ Section
  const renderFAQ = () => (
    <div className="space-y-6">
      {/* Header */}
      <div className="text-center">
        <HelpCircle className="w-12 h-12 text-blue-600 mx-auto mb-4" />
        <h2 className="text-2xl font-bold text-gray-900">Frequently Asked Questions</h2>
        <p className="text-gray-600">Find quick answers to common questions</p>
      </div>

      {/* Search and Filter */}
      <div className="bg-white rounded-lg shadow-sm border p-6">
        <div className="flex flex-col md:flex-row gap-4">
          <div className="flex-1 relative">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5" />
            <input
              type="text"
              placeholder="Search FAQs..."
              value={faqSearch}
              onChange={(e) => setFaqSearch(e.target.value)}
              className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
          </div>
          <select
            value={selectedFaqCategory}
            onChange={(e) => setSelectedFaqCategory(e.target.value)}
            className="border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          >
            <option value="all">All Categories</option>
            <option value="nutrition">Nutrition</option>
            <option value="integration">Integration</option>
            <option value="billing">Billing</option>
            <option value="privacy">Privacy</option>
          </select>
        </div>
      </div>

      {/* FAQ List */}
      <div className="space-y-4">
        {filteredFaqs.map((faq) => (
          <div key={faq.id} className="bg-white border rounded-lg p-6">
            <h3 className="text-lg font-medium text-gray-900 mb-3">{faq.question}</h3>
            <p className="text-gray-600 mb-4">{faq.answer}</p>
            
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-4">
                <div className="flex items-center space-x-1">
                  {faq.tags.map((tag, index) => (
                    <span key={index} className="px-2 py-1 bg-gray-100 text-gray-600 text-xs rounded-full">
                      {tag}
                    </span>
                  ))}
                </div>
              </div>
              
              <div className="flex items-center space-x-4">
                <span className="text-sm text-gray-500">Was this helpful?</span>
                <div className="flex items-center space-x-2">
                  <button className="flex items-center space-x-1 text-green-600 hover:text-green-700">
                    <ThumbsUp className="w-4 h-4" />
                    <span className="text-sm">{faq.helpful}</span>
                  </button>
                  <button className="flex items-center space-x-1 text-red-600 hover:text-red-700">
                    <ThumbsDown className="w-4 h-4" />
                    <span className="text-sm">{faq.notHelpful}</span>
                  </button>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );

  // Render Help Center
  const renderHelpCenter = () => (
    <div className="space-y-6">
      {/* Header */}
      <div className="text-center">
        <BookOpen className="w-12 h-12 text-blue-600 mx-auto mb-4" />
        <h2 className="text-2xl font-bold text-gray-900">Help Center</h2>
        <p className="text-gray-600">Comprehensive guides and tutorials</p>
      </div>

      {/* Categories */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white border rounded-lg p-6 hover:shadow-md transition-shadow">
          <Zap className="w-8 h-8 text-yellow-600 mb-4" />
          <h3 className="text-lg font-semibold text-gray-900 mb-2">Getting Started</h3>
          <p className="text-gray-600 mb-4">Learn the basics and set up your account</p>
          <button className="text-blue-600 hover:text-blue-700 flex items-center space-x-1">
            <span>View Articles</span>
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>

        <div className="bg-white border rounded-lg p-6 hover:shadow-md transition-shadow">
          <Heart className="w-8 h-8 text-red-600 mb-4" />
          <h3 className="text-lg font-semibold text-gray-900 mb-2">Health & Nutrition</h3>
          <p className="text-gray-600 mb-4">Advanced nutrition tracking and health insights</p>
          <button className="text-blue-600 hover:text-blue-700 flex items-center space-x-1">
            <span>View Articles</span>
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>

        <div className="bg-white border rounded-lg p-6 hover:shadow-md transition-shadow">
          <Settings className="w-8 h-8 text-gray-600 mb-4" />
          <h3 className="text-lg font-semibold text-gray-900 mb-2">Troubleshooting</h3>
          <p className="text-gray-600 mb-4">Solutions to common problems and issues</p>
          <button className="text-blue-600 hover:text-blue-700 flex items-center space-x-1">
            <span>View Articles</span>
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* Popular Articles */}
      <div className="bg-white rounded-lg shadow-sm border p-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">Popular Articles</h3>
        <div className="space-y-4">
          {helpArticles.map((article) => (
            <div key={article.id} className="flex items-center justify-between p-4 border rounded-lg hover:bg-gray-50 transition-colors">
              <div className="flex-1">
                <h4 className="font-medium text-gray-900">{article.title}</h4>
                <div className="flex items-center space-x-4 mt-1 text-sm text-gray-500">
                  <span>{article.readTime} read</span>
                  <span>{article.views} views</span>
                  <div className="flex items-center space-x-1">
                    <Star className="w-4 h-4 text-yellow-500 fill-current" />
                    <span>{article.rating}</span>
                  </div>
                </div>
              </div>
              <button className="text-blue-600 hover:text-blue-700">
                <ArrowRight className="w-5 h-5" />
              </button>
            </div>
          ))}
        </div>
      </div>
    </div>
  );

  // Render Community Forum
  const renderCommunityForum = () => (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <div className="flex items-center space-x-3 mb-2">
            <Users className="w-8 h-8 text-blue-600" />
            <h2 className="text-2xl font-bold text-gray-900">Community Forum</h2>
          </div>
          <p className="text-gray-600">Connect with other users and share experiences</p>
        </div>
        <button className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 transition-colors flex items-center space-x-2">
          <Plus className="w-4 h-4" />
          <span>New Post</span>
        </button>
      </div>

      {/* Forum Stats */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="bg-white border rounded-lg p-4 text-center">
          <MessageSquare className="w-6 h-6 text-blue-600 mx-auto mb-2" />
          <div className="text-2xl font-bold text-gray-900">1,234</div>
          <div className="text-sm text-gray-600">Total Posts</div>
        </div>
        <div className="bg-white border rounded-lg p-4 text-center">
          <Users className="w-6 h-6 text-green-600 mx-auto mb-2" />
          <div className="text-2xl font-bold text-gray-900">567</div>
          <div className="text-sm text-gray-600">Active Members</div>
        </div>
        <div className="bg-white border rounded-lg p-4 text-center">
          <CheckCircle className="w-6 h-6 text-purple-600 mx-auto mb-2" />
          <div className="text-2xl font-bold text-gray-900">89%</div>
          <div className="text-sm text-gray-600">Solved Rate</div>
        </div>
        <div className="bg-white border rounded-lg p-4 text-center">
          <Clock className="w-6 h-6 text-orange-600 mx-auto mb-2" />
          <div className="text-2xl font-bold text-gray-900">2.4h</div>
          <div className="text-sm text-gray-600">Avg Response</div>
        </div>
      </div>

      {/* Forum Posts */}
      <div className="bg-white rounded-lg shadow-sm border">
        <div className="p-6 border-b">
          <h3 className="text-lg font-semibold text-gray-900">Recent Discussions</h3>
        </div>
        <div className="divide-y">
          {forumPosts.map((post) => (
            <div key={post.id} className="p-6 hover:bg-gray-50 transition-colors">
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <div className="flex items-center space-x-3 mb-2">
                    <h4 className="font-medium text-gray-900">{post.title}</h4>
                    {post.solved && (
                      <span className="px-2 py-1 bg-green-100 text-green-600 text-xs rounded-full">
                        Solved
                      </span>
                    )}
                  </div>
                  <div className="flex items-center space-x-4 text-sm text-gray-500 mb-2">
                    <span>by {post.author}</span>
                    <span>in {post.category}</span>
                    <span>{post.lastActivity}</span>
                  </div>
                  <div className="flex items-center space-x-4 text-sm text-gray-500">
                    <div className="flex items-center space-x-1">
                      <MessageCircle className="w-4 h-4" />
                      <span>{post.replies} replies</span>
                    </div>
                    <div className="flex items-center space-x-1">
                      <Eye className="w-4 h-4" />
                      <span>{post.views} views</span>
                    </div>
                    <div className="flex items-center space-x-1">
                      <ThumbsUp className="w-4 h-4" />
                      <span>{post.likes} likes</span>
                    </div>
                  </div>
                </div>
                <button className="text-blue-600 hover:text-blue-700">
                  <ArrowRight className="w-5 h-5" />
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );

  // Render Support Analytics
  const renderSupportAnalytics = () => (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h2 className="text-2xl font-bold text-gray-900">Support Analytics</h2>
        <p className="text-gray-600">Overview of support performance and metrics</p>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <div className="bg-white border rounded-lg p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm text-gray-600">Total Tickets</p>
              <p className="text-2xl font-bold text-gray-900">{analyticsData.totalTickets}</p>
            </div>
            <Ticket className="w-8 h-8 text-blue-600" />
          </div>
        </div>

        <div className="bg-white border rounded-lg p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm text-gray-600">Open Tickets</p>
              <p className="text-2xl font-bold text-red-600">{analyticsData.openTickets}</p>
            </div>
            <AlertCircle className="w-8 h-8 text-red-600" />
          </div>
        </div>

        <div className="bg-white border rounded-lg p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm text-gray-600">Resolved Tickets</p>
              <p className="text-2xl font-bold text-green-600">{analyticsData.resolvedTickets}</p>
            </div>
            <CheckCircle className="w-8 h-8 text-green-600" />
          </div>
        </div>

        <div className="bg-white border rounded-lg p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm text-gray-600">Avg Response Time</p>
              <p className="text-2xl font-bold text-blue-600">{analyticsData.avgResponseTime}</p>
            </div>
            <Clock className="w-8 h-8 text-blue-600" />
          </div>
        </div>
      </div>

      {/* Charts and Additional Metrics */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="bg-white border rounded-lg p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Top Issues</h3>
          <div className="space-y-3">
            {analyticsData.topIssues.map((issue, index) => (
              <div key={index} className="flex items-center justify-between">
                <span className="text-gray-700">{issue.issue}</span>
                <div className="flex items-center space-x-2">
                  <div className="w-20 bg-gray-200 rounded-full h-2">
                    <div 
                      className="bg-blue-600 h-2 rounded-full" 
                      style={{ width: `${(issue.count / 34) * 100}%` }}
                    ></div>
                  </div>
                  <span className="text-sm text-gray-600">{issue.count}</span>
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="bg-white border rounded-lg p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Customer Satisfaction</h3>
          <div className="text-center">
            <div className="text-4xl font-bold text-green-600 mb-2">
              {analyticsData.customerSatisfaction}/5.0
            </div>
            <div className="flex justify-center space-x-1 mb-4">
              {[1, 2, 3, 4, 5].map((star) => (
                <Star 
                  key={star} 
                  className={`w-6 h-6 ${star <= Math.floor(analyticsData.customerSatisfaction) ? 'text-yellow-500 fill-current' : 'text-gray-300'}`} 
                />
              ))}
            </div>
            <p className="text-gray-600">Based on 1,234 reviews</p>
          </div>
        </div>
      </div>
    </div>
  );

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center space-x-4">
              <Headphones className="w-8 h-8 text-blue-600" />
              <h1 className="text-xl font-semibold text-gray-900">Customer Support</h1>
            </div>
            <div className="flex items-center space-x-4">
              <div className="flex items-center space-x-2 text-sm text-gray-600">
                <div className="w-2 h-2 bg-green-500 rounded-full"></div>
                <span>Support Online</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Navigation Tabs */}
      <div className="bg-white border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex space-x-8 overflow-x-auto">
            {[
              { id: 'live-chat', label: 'Live Chat', icon: MessageCircle },
              { id: 'tickets', label: 'Support Tickets', icon: Ticket },
              { id: 'contact', label: 'Contact Form', icon: Mail },
              { id: 'faq', label: 'FAQ', icon: HelpCircle },
              { id: 'help-center', label: 'Help Center', icon: BookOpen },
              { id: 'community', label: 'Community', icon: Users },
              { id: 'analytics', label: 'Analytics', icon: BarChart3 }
            ].map((tab) => {
              const Icon = tab.icon;
              return (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`flex items-center space-x-2 py-4 px-1 border-b-2 font-medium text-sm whitespace-nowrap ${
                    activeTab === tab.id
                      ? 'border-blue-500 text-blue-600'
                      : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                  }`}
                >
                  <Icon className="w-4 h-4" />
                  <span>{tab.label}</span>
                </button>
              );
            })}
          </div>
        </div>
      </div>

      {/* Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {activeTab === 'live-chat' && renderLiveChat()}
        {activeTab === 'tickets' && renderSupportTickets()}
        {activeTab === 'contact' && renderContactForm()}
        {activeTab === 'faq' && renderFAQ()}
        {activeTab === 'help-center' && renderHelpCenter()}
        {activeTab === 'community' && renderCommunityForum()}
        {activeTab === 'analytics' && renderSupportAnalytics()}
      </div>
    </div>
  );
};

export default CustomerSupportPage;

