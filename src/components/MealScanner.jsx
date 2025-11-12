import React, { useState, useRef, useCallback, useMemo } from 'react';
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

  // Start camera stream with iOS-specific handling
  const startCamera = useCallback(async () => {
    try {
      // iOS-specific camera constraints
      const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent);
      const constraints = {
        video: {
          facingMode: 'environment', // Use back camera on mobile
          width: { ideal: isIOS ? 1920 : 1280 },
          height: { ideal: isIOS ? 1080 : 720 },
          // iOS-specific fixes
          ...(isIOS && {
            facingMode: { exact: 'environment' },
            width: { min: 640, ideal: 1920, max: 1920 },
            height: { min: 480, ideal: 1080, max: 1080 }
          })
        }
      };

      // Request camera permissions with fallbacks
      let stream;
      try {
        stream = await navigator.mediaDevices.getUserMedia(constraints);
      } catch (iosError) {
        // Fallback for iOS strict mode
        if (isIOS && iosError.name === 'OverconstrainedError') {
          const fallbackConstraints = {
            video: {
              width: { ideal: 1280 },
              height: { ideal: 720 },
              facingMode: 'environment'
            }
          };
          stream = await navigator.mediaDevices.getUserMedia(fallbackConstraints);
        } else {
          throw iosError;
        }
      }

      streamRef.current = stream;
      if (videoRef.current) {
        videoRef.current.srcObject = stream;
        
        // iOS-specific video loading fix
        if (isIOS) {
          videoRef.current.play().catch(e => {
            console.warn('iOS video play failed:', e);
            // Retry after a short delay
            setTimeout(() => {
              videoRef.current?.play().catch(console.warn);
            }, 100);
          });
        }
      }
      setShowCamera(true);
      setError(null);
    } catch (err) {
      console.error('Camera access error:', err);
      let errorMessage = 'Unable to access camera. Please check permissions or use file upload.';
      
      // iOS-specific error messages
      if (err.name === 'NotAllowedError') {
        errorMessage = 'Camera access denied. Please allow camera access in your browser settings and refresh.';
      } else if (err.name === 'NotFoundError') {
        errorMessage = 'No camera found. Please use a device with a camera or upload an image.';
      } else if (err.name === 'NotReadableError') {
        errorMessage = 'Camera is already in use by another application. Please close other apps and try again.';
      } else if (err.name === 'OverconstrainedError') {
        errorMessage = 'Camera does not support the required settings. Please try uploading an image instead.';
      }
      
      setError(errorMessage);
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

  // Analyze meal using API with timeout
  // Memoize the analyzeMeal function to prevent unnecessary re-renders
  const analyzeMeal = useCallback(async (file) => {
    // Create AbortController for timeout
    const controller = new AbortController();
    const timeoutId = setTimeout(() => {
      controller.abort();
      setError('Analysis timed out. Please try again with a smaller image.');
    }, 45000); // 45-second timeout for this component

    setIsScanning(true);
    setError(null);
    
    try {
      // Validate file size for iOS
      const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent);
      if (isIOS && file.size > 10 * 1024 * 1024) { // 10MB limit for iOS
        throw new Error('Image file is too large for iOS devices. Please use an image under 10MB.');
      }

      const formData = new FormData();
      formData.append('image', file);
      formData.append('timestamp', new Date().toISOString());
      formData.append('user_id', '123'); // Demo user ID
      formData.append('notes', 'Analyzed via meal scanner');
      
      const token = localStorage.getItem('token');
      const response = await fetch('/api/food/scan-meal', {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`,
        },
        body: formData,
        signal: controller.signal,
      });
      
      clearTimeout(timeoutId);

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
      clearTimeout(timeoutId);
      
      // Handle different error types
      if (err.name === 'AbortError') {
        setError('Analysis timed out. Please try again with a smaller image.');
      } else if (err.message && err.message.includes('NetworkError')) {
        setError('Network connection failed. Please check your internet connection.');
      } else if (err.message && err.message.includes('Failed to fetch')) {
        setError('Unable to connect to server. Please try again later.');
      } else {
        setError(`Analysis failed: ${err.message}`);
      }
    } finally {
      setIsScanning(false);
    }
  }, [onAnalysisComplete]);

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
      <div className="grid grid-cols-2 gap-6 mb-8">
        <div className="bg-health-sky p-6 rounded-lg">
          <div className="flex items-center mb-3">
            <Zap className="w-5 h-5 text-blue-600 mr-2" />
            <span className="font-semibold text-blue-800">Calories</span>
          </div>
          <p className="text-2xl font-bold text-blue-600">{nutrition.calories}</p>
        </div>
        
        <div className="bg-health-mint p-6 rounded-lg">
          <div className="flex items-center mb-3">
            <Heart className="w-5 h-5 text-green-600 mr-2" />
            <span className="font-semibold text-green-800">Health Score</span>
          </div>
          <p className="text-2xl font-bold text-green-600">{nutrition.health_score}/100</p>
        </div>
        
        <div className="bg-health-lavender p-6 rounded-lg">
          <div className="flex items-center mb-3">
            <TrendingUp className="w-5 h-5 text-purple-600 mr-2" />
            <span className="font-semibold text-purple-800">Protein</span>
          </div>
          <p className="text-xl font-bold text-purple-600">{nutrition.protein}g</p>
        </div>
        
        <div className="bg-health-peach p-6 rounded-lg">
          <div className="flex items-center mb-3">
            <Utensils className="w-5 h-5 text-orange-600 mr-2" />
            <span className="font-semibold text-orange-800">Carbs</span>
          </div>
          <p className="text-xl font-bold text-orange-600">{nutrition.carbohydrates}g</p>
        </div>
      </div>
    );
  };

  // Memoize the main component to prevent unnecessary re-renders
  return useMemo(() => (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-2xl max-w-4xl w-full max-h-[90vh] overflow-y-auto">
        {/* Header */}
        <div className="flex items-center justify-between p-8 border-b">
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

        <div className="p-8">
          {/* Camera/Upload Section - Optimized with conditional rendering */}
          {!capturedImage && !analysisResult && (
            <div className="space-y-8">
              <div className="text-center">
                <p className="text-gray-600 mb-8">
                  Capture or upload a photo of your meal for AI-powered nutritional analysis
                </p>
                
                {showCamera ? (
                  <div className="relative">
                    <video
                      ref={videoRef}
                      autoPlay
                      playsInline
                      muted
                      className="w-full max-w-md mx-auto rounded-lg"
                    />
                    <div className="flex justify-center mt-4 space-x-4">
                      <button
                        onClick={capturePhoto}
                        className="bg-health-sky text-white px-6 py-3 rounded-lg hover:bg-health-sky-hover transition-colors flex items-center"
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
                      className="bg-health-sky text-white px-8 py-4 rounded-lg hover:bg-health-sky-hover transition-colors flex items-center justify-center"
                    >
                      <Camera className="w-6 h-6 mr-3" />
                      Use Camera
                    </button>
                    
                    <button
                      onClick={() => fileInputRef.current?.click()}
                      className="bg-health-mint text-white px-8 py-4 rounded-lg hover:bg-health-mint-hover transition-colors flex items-center justify-center"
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

          {/* Loading State - Optimized with CSS animation */}
          {isScanning && (
            <div className="text-center py-16">
              <div className="relative inline-flex items-center justify-center">
                <Loader2 className="w-12 h-12 text-health-sky animate-spin mx-auto mb-4" />
                <span className="ml-3 text-gray-800">Analyzing Your Meal</span>
              </div>
              <p className="text-gray-600 mt-3">Our AI is identifying ingredients and calculating nutrition...</p>
            </div>
          )}

          {/* Error State */}
          {error && (
            <div className="bg-red-50 border border-red-200 rounded-lg p-6 mb-8">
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
                <div className="bg-health-sky p-8 rounded-lg">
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
                      <div key={index} className="border rounded-lg p-6">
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
                <div className="bg-health-mint p-8 rounded-lg">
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
              <div className="flex justify-center space-x-6 pt-8">
                <button
                  onClick={resetScanner}
                  className="bg-gray-600 text-white px-6 py-3 rounded-lg hover:bg-gray-700 transition-colors"
                >
                  Scan Another Meal
                </button>
                <button
                  onClick={onClose}
                  className="bg-health-sky text-white px-6 py-3 rounded-lg hover:bg-health-sky-hover transition-colors"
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
  ), [capturedImage, analysisResult, isScanning, error, showCamera, startCamera, stopCamera, capturePhoto, handleFileUpload, resetScanner, onClose]);
};

export default MealScanner;