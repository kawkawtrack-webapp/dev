import React, { useState, useRef, useEffect } from "react";
import { Settings, User, Eye, CreditCard, ChevronDown } from "lucide-react";

function Header({ sidebarOpen }) {
    const [isDropdownOpen, setIsDropdownOpen] = useState(false);
    const dropdownRef = useRef(null);
  
    useEffect(() => {
      function handleClickOutside(event) {
        if (dropdownRef.current && !dropdownRef.current.contains(event.target)) {
          setIsDropdownOpen(false);
        }
      }
  
      document.addEventListener('mousedown', handleClickOutside);
      return () => {
        document.removeEventListener('mousedown', handleClickOutside);
      };
    }, []);
  
    return (
      <header 
        className={`fixed top-0 right-0 z-50 bg-surface/80 backdrop-blur border-b border-surface-border shadow-sm h-16 flex items-center justify-between px-6 transition-all duration-300 ${
          sidebarOpen ? 'left-64' : 'left-16'
        }`}
      >
        <div className="flex items-center gap-4">
          {/* Avatar Dropdown */}
          <div className="relative" ref={dropdownRef}>
            <button 
              onClick={() => setIsDropdownOpen(!isDropdownOpen)}
              className="flex items-center gap-2 p-1 rounded-full hover:bg-surface-hover transition-colors"
            >
              <div className="w-10 h-10 rounded-full bg-gradient-to-br from-primary to-primary-light flex items-center justify-center text-white font-semibold text-lg">
                U
              </div>
              <ChevronDown className={`h-4 w-4 text-text-secondary transition-transform ${isDropdownOpen ? 'rotate-180' : ''}`} />
            </button>
            
            {isDropdownOpen && (
              <div className="absolute top-full left-0 mt-2 w-48 bg-surface rounded-lg shadow-lg border border-surface-border py-2 z-50">
                <button 
                  className="w-full px-4 py-2 text-left text-sm text-text-primary hover:bg-surface-hover flex items-center gap-3 transition-colors"
                  onClick={() => setIsDropdownOpen(false)}
                >
                  <User className="h-4 w-4" />
                  View Profile
                </button>
                <button 
                  className="w-full px-4 py-2 text-left text-sm text-text-primary hover:bg-surface-hover flex items-center gap-3 transition-colors"
                  onClick={() => setIsDropdownOpen(false)}
                >
                  <Settings className="h-4 w-4" />
                  Settings
                </button>
                <button 
                  className="w-full px-4 py-2 text-left text-sm text-text-primary hover:bg-surface-hover flex items-center gap-3 transition-colors"
                  onClick={() => setIsDropdownOpen(false)}
                >
                  <Eye className="h-4 w-4" />
                  View Sub Status
                </button>
              </div>
            )}
          </div>
        </div>
        
        <div className="flex items-center gap-4">
          <button className="btn btn--outline btn--sm">Explore Tips</button>
          <button className="btn btn--secondary btn--sm btn--icon-only">
            <Settings className="h-4 w-4" />
          </button>
        </div>
      </header>
    );
  }

  export default Header;