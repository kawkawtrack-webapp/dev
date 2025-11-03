import { AlertCircle, CheckCircle2 } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

export const AuthAlert = ({ type, message, onClose }) => {
  const isError = type === 'error';
  
  return (
    <AnimatePresence>
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        exit={{ opacity: 0, y: -20 }}
        className={`rounded-lg p-4 mb-4 flex items-start space-x-3 ${
          isError ? 'bg-red-50 text-red-900' : 'bg-green-50 text-green-900'
        }`}
      >
        {isError ? (
          <AlertCircle className="h-5 w-5 text-red-400 mt-0.5" />
        ) : (
          <CheckCircle2 className="h-5 w-5 text-green-400 mt-0.5" />
        )}
        <div className="flex-1 text-sm">
          {message}
        </div>
        {onClose && (
          <button
            onClick={onClose}
            className="text-gray-400 hover:text-gray-500"
          >
            <span className="sr-only">Close</span>
            <svg className="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
              <path fillRule="evenodd" d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z" clipRule="evenodd" />
            </svg>
          </button>
        )}
      </motion.div>
    </AnimatePresence>
  );
};