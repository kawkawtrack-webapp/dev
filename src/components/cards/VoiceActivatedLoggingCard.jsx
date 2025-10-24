import React from 'react';

const VoiceActivatedLoggingCard = () => (
     <div className="bg-gray-50 p-6 rounded-2xl text-center shadow-lg hover:shadow-xl transition-all duration-300">
         <h3 className="font-semibold text-gray-700 mb-2">Make Commands</h3>
         <button className="w-24 h-24 btn btn--pastel-pink rounded-full my-4 flex items-center justify-center mx-auto shadow-lg hover:shadow-xl transition-all duration-300">
            <svg xmlns="http://www.w3.org/2000/svg" className="h-10 w-10" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 11a7 7 0 01-14 0m7 7v4m0 0H8m4 0h4m-4-8a3 3 0 01-3-3V5a3 3 0 116 0v6a3 3 0 01-3 3z" /></svg>
         </button>
         <div className="grid grid-cols-2 gap-4 text-left text-sm">
             <div>
                 <p className="font-semibold">Food Examples</p>
                 <ul className="list-disc list-inside text-gray-600">
                     <li>"I ate a chicken salad with 300 calories"</li>
                     <li>"Track my morning coffee"</li>
                 </ul>
             </div>
             <div>
                 <p className="font-semibold">Exercise Examples</p>
                 <ul className="list-disc list-inside text-gray-600">
                    <li>"I just ran 3 miles"</li>
                    <li>"Log 30 minutes of dancing"</li>
                 </ul>
             </div>
         </div>
     </div>
);

export default VoiceActivatedLoggingCard;