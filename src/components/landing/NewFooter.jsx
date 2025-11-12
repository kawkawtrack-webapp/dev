import React from "react";
import { formatTimestamp } from '../../utils/dateUtils';

const NewFooter = () => {
  return (
    <footer className="bg-background-secondary text-text-primary py-8">
      <div className="container mx-auto px-4 text-center">
        <p>&copy; {new Date().getFullYear()} KawKaw Track. All rights reserved.</p>
      </div>
    </footer>
  );
};

export default NewFooter;