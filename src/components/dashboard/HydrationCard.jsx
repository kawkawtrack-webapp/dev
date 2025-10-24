import React from "react";
import { Droplet } from "lucide-react";

function HydrationCard() {
    return (
      <div className="card">
        <div className="flex items-center justify-between mb-4">
          <h3 className="text-heading">Hydration</h3>
          <Droplet className="w-5 h-5 text-primary" />
        </div>
        <div className="space-y-2 mb-4">
          <div className="text-heading-xl font-bold">1.8L</div>
          <div className="text-caption text-text-secondary">Goal: 2.5L</div>
          <div className="w-full h-2 bg-surface-border rounded-full">
            <div className="h-2 bg-primary rounded-full" style={{ width: "72%" }} />
          </div>
        </div>
        <div className="flex justify-center">
          <button className="btn btn--primary">
            Log Water
          </button>
        </div>
      </div>
    );
  }

export default HydrationCard;