import React from "react";
import { motion } from "framer-motion";
import { useNavigate } from "react-router-dom";

const Features = () => {
    const navigate = useNavigate();
    return (
      <section
        className="relative w-full py-12 sm:py-16 lg:py-20 bg-gradient-to-br from-indigo-50 via-white to-cyan-50"
        id="features"
      >
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center">
            <motion.h2 
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6 }}
              className="text-3xl sm:text-4xl font-bold tracking-tight"
            >
              Unlock a Healthier, Happier You
            </motion.h2>
            <motion.p 
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6, delay: 0.1 }}
              className="mt-4 text-base md:text-lg text-slate-600 max-w-2xl mx-auto"
            >
              KawKaw Track is more than just a tool—it's your partner in building a balanced and mindful lifestyle. Discover features designed to help you thrive.
            </motion.p>
          </div>
  
          <div className="mt-12 grid gap-8 md:grid-cols-2 lg:grid-cols-3">
            {/* Feature 1: Meal & Mood Logging */}
            <motion.div 
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6, delay: 0.2 }}
              className="p-8 bg-white rounded-xl shadow-lg hover:shadow-2xl transition-shadow duration-300"
            >
              <div className="inline-flex items-center justify-center w-12 h-12 rounded-full bg-indigo-100 text-indigo-600">
                {/* Icon for Meal & Mood */}
                <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" /></svg>
              </div>
              <h3 className="mt-6 text-xl font-bold">Meal & Mood Logging</h3>
              <p className="mt-2 text-slate-500">
                Easily log your meals and track your mood to see how they influence each other. Gain valuable insights into your eating habits and emotional well-being.
              </p>
            </motion.div>
  
            {/* Feature 2: Personalized Insights */}
            <motion.div 
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6, delay: 0.3 }}
              className="p-8 bg-white rounded-xl shadow-lg hover:shadow-2xl transition-shadow duration-300"
            >
              <div className="inline-flex items-center justify-center w-12 h-12 rounded-full bg-green-100 text-green-600">
                {/* Icon for Insights */}
                <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" /></svg>
              </div>
              <h3 className="mt-6 text-xl font-bold">Personalized Insights</h3>
              <p className="mt-2 text-slate-500">
                Our smart analytics provide personalized feedback and trends, helping you make informed decisions about your diet and lifestyle.
              </p>
            </motion.div>
  
            {/* Feature 3: Community & Support */}
            <motion.div 
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6, delay: 0.4 }}
              className="p-8 bg-white rounded-xl shadow-lg hover:shadow-2xl transition-shadow duration-300"
            >
              <div className="inline-flex items-center justify-center w-12 h-12 rounded-full bg-purple-100 text-purple-600">
                {/* Icon for Community */}
                <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" /></svg>
              </div>
              <h3 className="mt-6 text-xl font-bold">Community & Support</h3>
              <p className="mt-2 text-slate-500">
                Connect with others on a similar journey. Share experiences, get advice, and stay motivated with our supportive community.
              </p>
            </motion.div>
          </div>
  
          {/* Join Community Section */}
          <motion.div 
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.5 }}
            className="mt-16 bg-indigo-600 rounded-2xl p-8 sm:p-12 text-center text-white shadow-2xl cursor-pointer"
            onClick={() => navigate('/forum')}
          >
            <h3 className="text-2xl sm:text-3xl font-bold">Join the KawKaw Track Community</h3>
            <p className="mt-4 text-indigo-200 max-w-2xl mx-auto">
              Ready to take the next step? Join our community forum to share your progress, ask questions, and connect with others who are passionate about health and wellness.
            </p>
            <button className="mt-8 btn btn-light px-8 py-3 text-base font-semibold rounded-lg shadow-lg hover:shadow-xl transition-all duration-300 transform hover:-translate-y-1">
              Visit the Forum
            </button>
          </motion.div>
        </div>
      </section>
    );
  };

  export default Features;