import React, { useState, useRef, useCallback } from 'react';
import { Camera, Upload, X, Loader2, Utensils, Zap, Heart, TrendingUp } from 'lucide-react';

const MealScanner = ({ onClose, onAnalysisComplete }) => {
  const [isScanning, setIsScanning] = useState(false);
  const [analysisResult, setAnalysisResult] = useState(null);
  const [error, setError] = useState(null);
  const [capturedImage, setCapturedImage] = useState(null);
  const [showCamera, setShowCamera] = useState(false);
  
  const videoRef = useRef(null);
  const canvasRef = useRef(null);
  const fileInputRef = useRef(null);
  const streamRef = useRef(null);

  // Start camera stream
  const startCamera = useCallback(async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ 
        video: { facingMode: 'environment' } // Use back camera on mobile
      });
      streamRef.current = stream;
      if (videoRef.current) {
        videoRef.current.srcObject = stream;
      }
      setShowCamera(true);
      setError(null);
    } catch (err) {
      setError('Unable to access camera. Please check permissions or use file upload.');
    }
  }, []);

  // Stop camera stream
  const stopCamera = useCallback(() => {
    if (streamRef.current) {
      streamRef.current.getTracks().forEach(track => track.stop());
      streamRef.current = null;
    }
    setShowCamera(false);
  }, []);

  // Capture photo from camera
  const capturePhoto = useCallback(() => {
    if (videoRef.current && canvasRef.current) {
      const canvas = canvasRef.current;
      const video = videoRef.current;
      
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      
      const ctx = canvas.getContext('2d');
      ctx.drawImage(video, 0, 0);
      
      canvas.toBlob((blob) => {
        const file = new File([blob], 'meal-photo.jpg', { type: 'image/jpeg' });
        setCapturedImage(URL.createObjectURL(blob));
        analyzeMeal(file);
      }, 'image/jpeg', 0.8);
      
      stopCamera();
    }
  }, [stopCamera]);

  // Handle file upload
  const handleFileUpload = useCallback((event) => {
    const file = event.target.files[0];
    if (file && file.type.startsWith('image/')) {
      setCapturedImage(URL.createObjectURL(file));
      analyzeMeal(file);
    } else {
      setError('Please select a valid image file.');
    }
  }, []);

  // Analyze meal using API
  const analyzeMeal = async (file) => {
    setIsScanning(true);
    setError(null);
    
    try {
      const formData = new FormData();
      formData.append('file', file);
      
      const token = localStorage.getItem('token');
      const response = await fetch('http://localhost:8000/api/scan-meal', {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`,
        },
        body: formData,
      });
      
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      
      const result = await response.json();
      
      if (result.success) {
        setAnalysisResult(result.data);
        if (onAnalysisComplete) {
          onAnalysisComplete(result.data);
        }
      } else {
        throw new Error(result.message || 'Analysis failed');
      }
    } catch (err) {
      setError(`Analysis failed: ${err.message}`);
    } finally {
      setIsScanning(false);
    }
  };

  // Reset scanner
  const resetScanner = () => {
    setCapturedImage(null);
    setAnalysisResult(null);
    setError(null);
    setIsScanning(false);
    stopCamera();
  };

  // Render nutrition summary
  const renderNutritionSummary = (nutrition) => {
    if (!nutrition) return null;
    
    return (
      <div className="grid grid-cols-2 gap-4 mb-6">
        <div className="bg-blue-50 p-4 rounded-lg">
          <div className="flex items-center mb-2">
            <Zap className="w-5 h-5 text-blue-600 mr-2" />
            <span className="font-semibold text-blue-800">Calories</span>
          </div>
          <p className="text-2xl font-bold text-blue-600">{nutrition.calories}</p>
        </div>
        
        <div className="bg-green-50 p-4 rounded-lg">
          <div className="flex items-center mb-2">
            <Heart className="w-5 h-5 text-green-600 mr-2" />
            <span className="font-semibold text-green-800">Health Score</span>
          </div>
          <p className="text-2xl font-bold text-green-600">{nutrition.health_score}/100</p>
        </div>
        
        <div className="bg-purple-50 p-4 rounded-lg">
          <div className="flex items-center mb-2">
            <TrendingUp className="w-5 h-5 text-purple-600 mr-2" />
            <span className="font-semibold text-purple-800">Protein</span>
          </div>
          <p className="text-xl font-bold text-purple-600">{nutrition.protein}g</p>
        </div>
        
        <div className="bg-orange-50 p-4 rounded-lg">
          <div className="flex items-center mb-2">
            <Utensils className="w-5 h-5 text-orange-600 mr-2" />
            <span className="font-semibold text-orange-800">Carbs</span>
          </div>
          <p className="text-xl font-bold text-orange-600">{nutrition.carbohydrates}g</p>
        </div>
      </div>
    );
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-2xl max-w-4xl w-full max-h-[90vh] overflow-y-auto">
        {/* Header */}
        <div className="flex items-center justify-between p-6 border-b">
          <div className="flex items-center">
            <Utensils className="w-6 h-6 text-blue-600 mr-3" />
            <h2 className="text-2xl font-bold text-gray-800">Meal Scanner</h2>
          </div>
          <button
            onClick={onClose}
            className="p-2 hover:bg-gray-100 rounded-full transition-colors"
          >
            <X className="w-6 h-6 text-gray-600" />
          </button>
        </div>

        <div className="p-6">
          {/* Camera/Upload Section */}
          {!capturedImage && !analysisResult && (
            <div className="space-y-6">
              <div className="text-center">
                <p className="text-gray-600 mb-6">
                  Capture or upload a photo of your meal for AI-powered nutritional analysis
                </p>
                
                {showCamera ? (
                  <div className="relative">
                    <video
                      ref={videoRef}
                      autoPlay
                      playsInline
                      className="w-full max-w-md mx-auto rounded-lg"
                    />
                    <div className="flex justify-center mt-4 space-x-4">
                      <button
                        onClick={capturePhoto}
                        className="bg-blue-600 text-white px-6 py-3 rounded-lg hover:bg-blue-700 transition-colors flex items-center"
                      >
                        <Camera className="w-5 h-5 mr-2" />
                        Capture Photo
                      </button>
                      <button
                        onClick={stopCamera}
                        className="bg-gray-600 text-white px-6 py-3 rounded-lg hover:bg-gray-700 transition-colors"
                      >
                        Cancel
                      </button>
                    </div>
                  </div>
                ) : (
                  <div className="flex flex-col sm:flex-row gap-4 justify-center">
                    <button
                      onClick={startCamera}
                      className="bg-blue-600 text-white px-8 py-4 rounded-lg hover:bg-blue-700 transition-colors flex items-center justify-center"
                    >
                      <Camera className="w-6 h-6 mr-3" />
                      Use Camera
                    </button>
                    
                    <button
                      onClick={() => fileInputRef.current?.click()}
                      className="bg-green-600 text-white px-8 py-4 rounded-lg hover:bg-green-700 transition-colors flex items-center justify-center"
                    >
                      <Upload className="w-6 h-6 mr-3" />
                      Upload Photo
                    </button>
                  </div>
                )}
                
                <input
                  ref={fileInputRef}
                  type="file"
                  accept="image/*"
                  onChange={handleFileUpload}
                  className="hidden"
                />
              </div>
            </div>
          )}

          {/* Loading State */}
          {isScanning && (
            <div className="text-center py-12">
              <Loader2 className="w-12 h-12 text-blue-600 animate-spin mx-auto mb-4" />
              <h3 className="text-xl font-semibold text-gray-800 mb-2">Analyzing Your Meal</h3>
              <p className="text-gray-600">Our AI is identifying ingredients and calculating nutrition...</p>
            </div>
          )}

          {/* Error State */}
          {error && (
            <div className="bg-red-50 border border-red-200 rounded-lg p-4 mb-6">
              <p className="text-red-800">{error}</p>
              <button
                onClick={resetScanner}
                className="mt-2 text-red-600 hover:text-red-800 font-medium"
              >
                Try Again
              </button>
            </div>
          )}

          {/* Results */}
          {analysisResult && (
            <div className="space-y-6">
              {/* Captured Image */}
              {capturedImage && (
                <div className="text-center">
                  <img
                    src={capturedImage}
                    alt="Captured meal"
                    className="max-w-md mx-auto rounded-lg shadow-lg"
                  />
                </div>
              )}

              {/* Meal Title */}
              <div className="text-center">
                <h3 className="text-2xl font-bold text-gray-800 mb-2">
                  {analysisResult.title || 'Meal Analysis'}
                </h3>
                <p className="text-gray-600">
                  {analysisResult.meta_description}
                </p>
              </div>

              {/* Nutrition Summary */}
              {analysisResult.total_nutrition && renderNutritionSummary(analysisResult.total_nutrition)}

              {/* Executive Summary */}
              {analysisResult.executive_summary && (
                <div className="bg-blue-50 p-6 rounded-lg">
                  <h4 className="font-semibold text-blue-800 mb-3">Analysis Summary</h4>
                  <p className="text-blue-700">{analysisResult.executive_summary}</p>
                </div>
              )}

              {/* Detected Foods */}
              {analysisResult.detected_foods && analysisResult.detected_foods.length > 0 && (
                <div>
                  <h4 className="font-semibold text-gray-800 mb-4">Detected Foods</h4>
                  <div className="grid gap-4">
                    {analysisResult.detected_foods.map((food, index) => (
                      <div key={index} className="border rounded-lg p-4">
                        <div className="flex justify-between items-start mb-2">
                          <h5 className="font-medium text-gray-800">{food.name}</h5>
                          <span className="text-sm text-gray-600">{food.portion_size}</span>
                        </div>
                        {food.nutrition && (
                          <div className="grid grid-cols-4 gap-2 text-sm">
                            <div>
                              <span className="text-gray-600">Calories:</span>
                              <span className="ml-1 font-medium">{food.nutrition.calories}</span>
                            </div>
                            <div>
                              <span className="text-gray-600">Protein:</span>
                              <span className="ml-1 font-medium">{food.nutrition.protein}g</span>
                            </div>
                            <div>
                              <span className="text-gray-600">Carbs:</span>
                              <span className="ml-1 font-medium">{food.nutrition.carbohydrates}g</span>
                            </div>
                            <div>
                              <span className="text-gray-600">Fat:</span>
                              <span className="ml-1 font-medium">{food.nutrition.fat}g</span>
                            </div>
                          </div>
                        )}
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* Health Insights */}
              {analysisResult.health_insights && analysisResult.health_insights.length > 0 && (
                <div className="bg-green-50 p-6 rounded-lg">
                  <h4 className="font-semibold text-green-800 mb-3">Health Insights</h4>
                  <ul className="space-y-2">
                    {analysisResult.health_insights.map((insight, index) => (
                      <li key={index} className="text-green-700 flex items-start">
                        <span className="w-2 h-2 bg-green-500 rounded-full mt-2 mr-3 flex-shrink-0"></span>
                        {insight}
                      </li>
                    ))}
                  </ul>
                </div>
              )}

              {/* Action Buttons */}
              <div className="flex justify-center space-x-4 pt-6">
                <button
                  onClick={resetScanner}
                  className="bg-gray-600 text-white px-6 py-3 rounded-lg hover:bg-gray-700 transition-colors"
                >
                  Scan Another Meal
                </button>
                <button
                  onClick={onClose}
                  className="bg-blue-600 text-white px-6 py-3 rounded-lg hover:bg-blue-700 transition-colors"
                >
                  Done
                </button>
              </div>
            </div>
          )}
        </div>

        {/* Hidden canvas for photo capture */}
        <canvas ref={canvasRef} className="hidden" />
      </div>
    </div>
  );
};

export default MealScanner;