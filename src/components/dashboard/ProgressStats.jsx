import React from "react";

function ProgressStats() {
    return (
      <div className="card">
        <h3 className="text-heading mb-4">Your Progress</h3>
        <div className="space-y-3">
          <div className="flex justify-between items-center">
            <span className="text-text-secondary">Total Points</span>
            <span className="text-heading-lg font-bold">2,450</span>
          </div>
          <div className="flex justify-between items-center">
            <span className="text-text-secondary">Badges Earned</span>
            <span className="text-heading-lg font-bold">12</span>
          </div>
          <div className="flex justify-between items-center">
            <span className="text-text-secondary">Streak Days</span>
            <span className="text-heading-lg font-bold">7</span>
          </div>
        </div>
        <div className="flex justify-center mt-4">
          <button className="btn btn--secondary">
            View Rewards
          </button>
        </div>
      </div>
    );
  }

export default ProgressStats;