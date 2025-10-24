import React from "react";

const NewFooter = () => {
    return (
      <footer className="w-full bg-slate-200 py-8">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex flex-col md:flex-row justify-between items-center">
            <p className="text-sm text-slate-500">
              &copy; {new Date().getFullYear()} KawKaw Track. All rights reserved.
            </p>
            <div className="flex gap-6 mt-4 md:mt-0">
              <a href="#" className="text-sm text-slate-500 hover:text-indigo-600 transition-colors">
                Terms of Service
              </a>
              <a href="#" className="text-sm text-slate-500 hover:text-indigo-600 transition-colors">
                Privacy Policy
              </a>
            </div>
          </div>
        </div>
      </footer>
    );
  };

  export default NewFooter;