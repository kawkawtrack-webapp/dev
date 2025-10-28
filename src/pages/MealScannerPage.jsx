import React, { useState, useRef, useCallback } from 'react';
import { Camera, Upload, Scan, Eye, Target, BarChart, Clock, CheckCircle, AlertCircle, TrendingUp, Zap, X, Play, Square } from 'lucide-react';
import MealTrackingNav from '../components/MealTrackingNav';

const MealScannerPage = ({ onNavClick, embedded = false, onClose }) => {
  const [isScanning, setIsScanning] = useState(false);
  const [scanResults, setScanResults] = useState(null);
  const [selectedImage, setSelectedImage] = useState(null);
  const [imagePreview, setImagePreview] = useState(null);
  const [error, setError] = useState(null);
  const [isUploading, setIsUploading] = useState(false);
  const [isCameraActive, setIsCameraActive] = useState(false);
  const [stream, setStream] = useState(null);
  
  const fileInputRef = useRef(null);
  const videoRef = useRef(null);
  const canvasRef = useRef(null);

  const handleImageSelect = (event) => {
    const file = event.target.files[0];
    if (file) {
      setSelectedImage(file);
      setError(null);
      
      // Create preview
      const reader = new FileReader();
      reader.onload = (e) => {
        setImagePreview(e.target.result);
      };
      reader.readAsDataURL(file);
    }
  };

  const handleImageUpload = async () => {
    if (!selectedImage) {
      setError('Please select an image first');
      return;
    }

    setIsUploading(true);
    setError(null);

    try {
      const formData = new FormData();
      formData.append('image', selectedImage);

      const response = await fetch('http://localhost:8000/scan-meal', {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const result = await response.json();
      setScanResults(result);
      setIsScanning(false);
    } catch (error) {
      console.error('Error uploading image:', error);
      setError('Failed to analyze image. Please try again.');
    } finally {
      setIsUploading(false);
    }
  };

  const handleScan = () => {
    if (selectedImage) {
      handleImageUpload();
    } else {
      setError('Please select an image to scan');
    }
  };

  const startCamera = useCallback(async () => {
    try {
      setError(null);
      const mediaStream = await navigator.mediaDevices.getUserMedia({
        video: {
          facingMode: 'environment', // Use back camera on mobile
          width: { ideal: 1280 },
          height: { ideal: 720 }
        }
      });
      
      setStream(mediaStream);
      setIsCameraActive(true);
      
      if (videoRef.current) {
        videoRef.current.srcObject = mediaStream;
        videoRef.current.play();
      }
    } catch (error) {
      console.error('Error accessing camera:', error);
      setError('Unable to access camera. Please check permissions or use file upload instead.');
    }
  }, []);

  const stopCamera = useCallback(() => {
    if (stream) {
      stream.getTracks().forEach(track => track.stop());
      setStream(null);
    }
    setIsCameraActive(false);
    if (videoRef.current) {
      videoRef.current.srcObject = null;
    }
  }, [stream]);

  const capturePhoto = useCallback(() => {
    if (!videoRef.current || !canvasRef.current) return;

    const video = videoRef.current;
    const canvas = canvasRef.current;
    const context = canvas.getContext('2d');

    // Set canvas dimensions to match video
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    // Draw the video frame to canvas
    context.drawImage(video, 0, 0, canvas.width, canvas.height);

    // Convert canvas to blob
    canvas.toBlob((blob) => {
      if (blob) {
        const file = new File([blob], 'camera-capture.jpg', { type: 'image/jpeg' });
        setSelectedImage(file);
        
        // Create preview
        const reader = new FileReader();
        reader.onload = (e) => {
          setImagePreview(e.target.result);
        };
        reader.readAsDataURL(file);
        
        // Stop camera after capture
        stopCamera();
      }
    }, 'image/jpeg', 0.8);
  }, [stopCamera]);

  const handleTakePhoto = () => {
    if (isCameraActive) {
      capturePhoto();
    } else {
      startCamera();
    }
  };

  const handleUploadClick = () => {
    fileInputRef.current?.click();
  };

  const clearImage = () => {
    setSelectedImage(null);
    setImagePreview(null);
    setScanResults(null);
    setError(null);
    stopCamera();
    if (fileInputRef.current) fileInputRef.current.value = '';
  };

  const totalNutrition = scanResults?.food_items?.reduce((acc, item) => ({
    calories: acc.calories + (item.nutrition_data?.calories || 0),
    protein: acc.protein + (item.nutrition_data?.protein || 0),
    carbs: acc.carbs + (item.nutrition_data?.carbohydrates || 0),
    fat: acc.fat + (item.nutrition_data?.fat || 0)
  }), { calories: 0, protein: 0, carbs: 0, fat: 0 }) || { calories: 0, protein: 0, carbs: 0, fat: 0 };

  return (
    <div className={embedded ? "" : "min-h-screen bg-gray-50 p-6"}>
      <div className="max-w-7xl mx-auto">
        {/* Navigation */}
        {!embedded && <MealTrackingNav onNavClick={onNavClick} activePage="MealScanner" />}
        
        {/* Header */}
        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">📸🍎 Meal Recognition</h1>
            <p className="text-gray-600">Advanced food scanning powered by AI</p>
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Scanner Card */}
          <div className="lg:col-span-2">
            <div className="bg-white rounded-xl shadow-lg p-6">
              <div className="flex items-center justify-between mb-4">
                <span className="bg-orange-100 text-orange-800 text-sm font-medium px-3 py-1 rounded-full">
                  AI-Powered Food Scanner
                </span>
              </div>

              {/* Viewfinder */}
              <div className="relative bg-black rounded-lg h-80 flex items-center justify-center mb-6 overflow-hidden">
                <div className="absolute inset-4 border-2 border-orange-500 rounded-lg opacity-50 z-10"></div>
                
                {/* Camera Preview */}
                {isCameraActive && (
                  <video
                    ref={videoRef}
                    autoPlay
                    playsInline
                    muted
                    className="w-full h-full object-cover rounded-lg"
                  />
                )}
                
                {/* Hidden Canvas for Capture */}
                <canvas ref={canvasRef} className="hidden" />
                
                {/* Image Preview */}
                {imagePreview && !isCameraActive ? (
                  <div className="relative w-full h-full p-4">
                    <img 
                      src={imagePreview} 
                      alt="Selected meal" 
                      className="w-full h-full object-cover rounded-lg"
                    />
                    <button
                      onClick={clearImage}
                      className="absolute top-6 right-6 bg-red-500 text-white rounded-full p-2 hover:bg-red-600 z-20"
                    >
                      <X className="h-4 w-4" />
                    </button>
                  </div>
                ) : isScanning || isUploading ? (
                  <div className="text-center z-10">
                    <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-orange-500 mx-auto mb-4"></div>
                    <p className="text-white text-lg">
                      {isUploading ? 'Uploading and analyzing...' : 'Analyzing your meal...'}
                    </p>
                  </div>
                ) : !isCameraActive && !imagePreview ? (
                  <div className="text-center z-10">
                    <Eye className="w-16 h-16 text-orange-500 mx-auto mb-4" />
                    <p className="text-white text-lg">Select or capture an image of your meal</p>
                  </div>
                ) : null}
                
                {/* Camera Controls Overlay */}
                {isCameraActive && (
                  <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 z-20">
                    <div className="flex items-center gap-4">
                      <button
                        onClick={stopCamera}
                        className="bg-red-500 text-white rounded-full p-3 hover:bg-red-600 transition-colors"
                        title="Stop Camera"
                      >
                        <Square className="h-6 w-6" />
                      </button>
                      <button
                        onClick={capturePhoto}
                        className="bg-white text-gray-800 rounded-full p-4 hover:bg-gray-100 transition-colors shadow-lg"
                        title="Capture Photo"
                      >
                        <Camera className="h-8 w-8" />
                      </button>
                    </div>
                  </div>
                )}
              </div>

              {/* Hidden file input */}
              <input
                ref={fileInputRef}
                type="file"
                accept="image/*"
                onChange={handleImageSelect}
                className="hidden"
              />
              
              {/* Error display */}
              {error && (
                <div className="mb-4 p-3 bg-red-100 border border-red-400 text-red-700 rounded-lg">
                  {error}
                </div>
              )}

              {/* Action Buttons */}
              <div className="grid grid-cols-3 gap-4">
                <button
                  onClick={handleScan}
                  disabled={isScanning || isUploading || !selectedImage}
                  className="bg-orange-500 hover:bg-orange-600 text-white font-medium py-3 px-4 rounded-lg flex items-center justify-center gap-2 transition-colors disabled:opacity-50"
                >
                  <Scan className="w-5 h-5" />
                  {isUploading ? 'Analyzing...' : isScanning ? 'Scanning...' : 'Scan Now'}
                </button>
                <button 
                  onClick={handleTakePhoto}
                  disabled={isScanning || isUploading}
                  className="bg-orange-500 hover:bg-orange-600 text-white font-medium py-3 px-4 rounded-lg flex items-center justify-center gap-2 transition-colors disabled:opacity-50"
                >
                  {isCameraActive ? <Square className="w-5 h-5" /> : <Camera className="w-5 h-5" />}
                  {isCameraActive ? 'Capture' : 'Use Camera'}
                </button>
                <button 
                  onClick={handleUploadClick}
                  disabled={isScanning || isUploading}
                  className="bg-blue-600 hover:bg-blue-700 text-white font-medium py-3 px-4 rounded-lg flex items-center justify-center gap-2 transition-colors border border-blue-600 disabled:opacity-50"
                >
                  <Upload className="w-5 h-5" />
                  Upload
                </button>
              </div>
            </div>

            {/* Features Card */}
            <div className="bg-white rounded-xl shadow-lg p-6 mt-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Features</h3>
              <div className="grid grid-cols-2 gap-4">
                <div className="flex items-center gap-3">
                  <Target className="w-5 h-5 text-orange-500" />
                  <span className="text-gray-700">Real-time overlay</span>
                </div>
                <div className="flex items-center gap-3">
                  <AlertCircle className="w-5 h-5 text-red-500" />
                  <span className="text-gray-700">Allergen warnings</span>
                </div>
                <div className="flex items-center gap-3">
                  <BarChart className="w-5 h-5 text-green-500" />
                  <span className="text-gray-700">Health scoring</span>
                </div>
                <div className="flex items-center gap-3">
                  <Zap className="w-5 h-5 text-yellow-500" />
                  <span className="text-gray-700">Multi-item recognition</span>
                </div>
                <div className="flex items-center gap-3">
                  <CheckCircle className="w-5 h-5 text-blue-500" />
                  <span className="text-gray-700">Barcode verification</span>
                </div>
                <div className="flex items-center gap-3">
                  <Clock className="w-5 h-5 text-purple-500" />
                  <span className="text-gray-700">Portion calculation</span>
                </div>
              </div>
            </div>
          </div>

          {/* Right Column */}
          <div className="space-y-6">
            {/* Accuracy Card */}
            <div className="bg-white rounded-xl shadow-lg p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Accuracy</h3>
              <div className="mb-2">
                <div className="flex justify-between text-sm text-gray-600 mb-1">
                  <span>Recognition Rate</span>
                  <span>94%</span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div className="bg-orange-500 h-2 rounded-full" style={{ width: '94%' }}></div>
                </div>
              </div>
            </div>

            {/* Feature Cards */}
            <div className="bg-white rounded-xl shadow-lg p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Quick Features</h3>
              <div className="space-y-4">
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 bg-orange-100 rounded-full flex items-center justify-center">
                    <Target className="w-5 h-5 text-orange-500" />
                  </div>
                  <div>
                    <h4 className="font-medium text-gray-900">Live Detection</h4>
                    <p className="text-sm text-gray-600">Real-time food identification</p>
                  </div>
                </div>
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center">
                    <BarChart className="w-5 h-5 text-blue-500" />
                  </div>
                  <div>
                    <h4 className="font-medium text-gray-900">Instant Macros</h4>
                    <p className="text-sm text-gray-600">Nutritional data in seconds</p>
                  </div>
                </div>
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 bg-green-100 rounded-full flex items-center justify-center">
                    <Clock className="w-5 h-5 text-green-500" />
                  </div>
                  <div>
                    <h4 className="font-medium text-gray-900">Quick Log</h4>
                    <p className="text-sm text-gray-600">One-tap meal logging</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Results Section */}
        {scanResults && (
          <div className="space-y-6">
            {/* Main Analysis Card */}
            <div className="bg-white rounded-xl shadow-lg p-6">
              <h3 className="text-xl font-bold text-gray-800 mb-4">🔍 AI Analysis Results</h3>
              
              {/* Overall Confidence */}
              <div className="mb-6">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-gray-600">Recognition Confidence</span>
                  <span className="font-semibold text-green-600">{scanResults.confidence || 85}%</span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div 
                    className="bg-green-500 h-2 rounded-full transition-all duration-500" 
                    style={{ width: `${scanResults.confidence || 85}%` }}
                  ></div>
                </div>
              </div>

              {/* Enhanced Food Items Grid */}
              <div className="grid gap-4 mb-6">
                {(scanResults.enhanced_food_items || scanResults.food_items || []).map((item, index) => (
                  <div key={index} className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow">
                    <div className="flex justify-between items-start mb-3">
                      <div className="flex-1">
                        <h4 className="font-semibold text-gray-800 text-lg">{item.name}</h4>
                        <div className="flex items-center gap-4 mt-1">
                          <p className="text-sm text-gray-600">Confidence: {item.confidence || 85}%</p>
                          {item.portion_size && (
                            <p className="text-sm text-gray-500">Portion: {item.portion_size}</p>
                          )}
                          {item.estimated_weight && (
                            <p className="text-sm text-gray-500">Weight: {item.estimated_weight}g</p>
                          )}
                        </div>
                        
                        {/* Health Benefits */}
                        {item.health_benefits && item.health_benefits.length > 0 && (
                          <div className="mt-2">
                            <p className="text-xs text-green-600 font-medium">Health Benefits:</p>
                            <div className="flex flex-wrap gap-1 mt-1">
                              {item.health_benefits.slice(0, 3).map((benefit, idx) => (
                                <span key={idx} className="bg-green-100 text-green-700 text-xs px-2 py-1 rounded">
                                  {benefit}
                                </span>
                              ))}
                            </div>
                          </div>
                        )}
                        
                        {/* Allergens */}
                        {item.allergens && item.allergens.length > 0 && (
                          <div className="mt-2">
                            <p className="text-xs text-red-600 font-medium">Allergens:</p>
                            <div className="flex flex-wrap gap-1 mt-1">
                              {item.allergens.map((allergen, idx) => (
                                <span key={idx} className="bg-red-100 text-red-700 text-xs px-2 py-1 rounded">
                                  ⚠️ {allergen}
                                </span>
                              ))}
                            </div>
                          </div>
                        )}
                        
                        {/* Dietary Tags */}
                        {item.dietary_tags && item.dietary_tags.length > 0 && (
                          <div className="mt-2">
                            <div className="flex flex-wrap gap-1">
                              {item.dietary_tags.map((tag, idx) => (
                                <span key={idx} className="bg-blue-100 text-blue-700 text-xs px-2 py-1 rounded">
                                  {tag}
                                </span>
                              ))}
                            </div>
                          </div>
                        )}
                      </div>
                      <button className="bg-blue-600 text-white px-3 py-1 rounded text-sm hover:bg-blue-700 transition-colors">
                        Add to Log
                      </button>
                    </div>
                    
                    {/* Enhanced Nutrition Data */}
                    {(item.nutrition_data || item.nutrition) && (
                      <div className="grid grid-cols-2 md:grid-cols-6 gap-3 text-sm bg-gray-50 p-3 rounded">
                        <div className="text-center">
                          <p className="text-gray-500">Calories</p>
                          <p className="font-semibold">{(item.nutrition_data || item.nutrition).calories || 0}</p>
                        </div>
                        <div className="text-center">
                          <p className="text-gray-500">Protein</p>
                          <p className="font-semibold">{(item.nutrition_data || item.nutrition).protein || 0}g</p>
                        </div>
                        <div className="text-center">
                          <p className="text-gray-500">Carbs</p>
                          <p className="font-semibold">{(item.nutrition_data || item.nutrition).carbohydrates || 0}g</p>
                        </div>
                        <div className="text-center">
                          <p className="text-gray-500">Fat</p>
                          <p className="font-semibold">{(item.nutrition_data || item.nutrition).fat || 0}g</p>
                        </div>
                        <div className="text-center">
                          <p className="text-gray-500">Fiber</p>
                          <p className="font-semibold">{(item.nutrition_data || item.nutrition).fiber || 0}g</p>
                        </div>
                        <div className="text-center">
                          <p className="text-gray-500">Sugar</p>
                          <p className="font-semibold">{(item.nutrition_data || item.nutrition).sugar || 0}g</p>
                        </div>
                      </div>
                    )}
                  </div>
                ))}
              </div>
            </div>

            {/* Comprehensive Nutrition & Health Analysis */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              {/* Total Nutrition Summary */}
              <div className="bg-white rounded-xl shadow-lg p-6">
                <h4 className="font-semibold text-gray-800 mb-4">📊 Complete Nutrition Profile</h4>
                {scanResults.total_nutrition && (
                  <div className="space-y-4">
                    {/* Macronutrients */}
                    <div>
                      <h5 className="text-sm font-medium text-gray-700 mb-2">Macronutrients</h5>
                      <div className="grid grid-cols-2 gap-3 text-sm">
                        <div className="bg-blue-50 p-3 rounded text-center">
                          <p className="text-xl font-bold text-blue-600">{scanResults.total_nutrition.calories || 0}</p>
                          <p className="text-gray-600">Calories</p>
                        </div>
                        <div className="bg-green-50 p-3 rounded text-center">
                          <p className="text-xl font-bold text-green-600">{scanResults.total_nutrition.protein || 0}g</p>
                          <p className="text-gray-600">Protein</p>
                        </div>
                        <div className="bg-yellow-50 p-3 rounded text-center">
                          <p className="text-xl font-bold text-yellow-600">{scanResults.total_nutrition.carbohydrates || 0}g</p>
                          <p className="text-gray-600">Carbs</p>
                        </div>
                        <div className="bg-red-50 p-3 rounded text-center">
                          <p className="text-xl font-bold text-red-600">{scanResults.total_nutrition.fat || 0}g</p>
                          <p className="text-gray-600">Fat</p>
                        </div>
                      </div>
                    </div>
                    
                    {/* Micronutrients */}
                    <div>
                      <h5 className="text-sm font-medium text-gray-700 mb-2">Key Micronutrients</h5>
                      <div className="grid grid-cols-3 gap-2 text-xs">
                        <div className="text-center p-2 bg-gray-50 rounded">
                          <p className="font-semibold">{scanResults.total_nutrition.fiber || 0}g</p>
                          <p className="text-gray-600">Fiber</p>
                        </div>
                        <div className="text-center p-2 bg-gray-50 rounded">
                          <p className="font-semibold">{scanResults.total_nutrition.sodium || 0}mg</p>
                          <p className="text-gray-600">Sodium</p>
                        </div>
                        <div className="text-center p-2 bg-gray-50 rounded">
                          <p className="font-semibold">{scanResults.total_nutrition.sugar || 0}g</p>
                          <p className="text-gray-600">Sugar</p>
                        </div>
                        {scanResults.total_nutrition.vitamin_c && (
                          <div className="text-center p-2 bg-gray-50 rounded">
                            <p className="font-semibold">{scanResults.total_nutrition.vitamin_c}mg</p>
                            <p className="text-gray-600">Vitamin C</p>
                          </div>
                        )}
                        {scanResults.total_nutrition.calcium && (
                          <div className="text-center p-2 bg-gray-50 rounded">
                            <p className="font-semibold">{scanResults.total_nutrition.calcium}mg</p>
                            <p className="text-gray-600">Calcium</p>
                          </div>
                        )}
                        {scanResults.total_nutrition.iron && (
                          <div className="text-center p-2 bg-gray-50 rounded">
                            <p className="font-semibold">{scanResults.total_nutrition.iron}mg</p>
                            <p className="text-gray-600">Iron</p>
                          </div>
                        )}
                      </div>
                    </div>
                  </div>
                )}
              </div>

              {/* Health Analysis */}
              <div className="bg-white rounded-xl shadow-lg p-6">
                <h4 className="font-semibold text-gray-800 mb-4">🏥 Health Analysis</h4>
                
                {/* Health Score */}
                <div className="text-center mb-4">
                  <div className="relative w-24 h-24 mx-auto">
                    <svg className="w-24 h-24 transform -rotate-90" viewBox="0 0 36 36">
                      <path
                        d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                        fill="none"
                        stroke="#e5e7eb"
                        strokeWidth="2"
                      />
                      <path
                        d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                        fill="none"
                        stroke={
                          (scanResults.health_analysis?.health_score || scanResults.health_score || 75) >= 80 ? "#10b981" :
                          (scanResults.health_analysis?.health_score || scanResults.health_score || 75) >= 60 ? "#f59e0b" : "#ef4444"
                        }
                        strokeWidth="2"
                        strokeDasharray={`${scanResults.health_analysis?.health_score || scanResults.health_score || 75}, 100`}
                      />
                    </svg>
                    <div className="absolute inset-0 flex items-center justify-center">
                      <span className="text-xl font-bold text-green-600">
                        {scanResults.health_analysis?.health_score || scanResults.health_score || 75}
                      </span>
                    </div>
                  </div>
                  <p className="text-sm text-gray-600 mt-1">Health Score</p>
                </div>

                {/* Health Analysis Details */}
                {scanResults.health_analysis && (
                  <div className="space-y-3 text-sm">
                    {scanResults.health_analysis.nutritional_balance && (
                      <div className="flex justify-between">
                        <span className="text-gray-600">Nutritional Balance:</span>
                        <span className="font-medium">{scanResults.health_analysis.nutritional_balance}</span>
                      </div>
                    )}
                    {scanResults.health_analysis.caloric_density && (
                      <div className="flex justify-between">
                        <span className="text-gray-600">Caloric Density:</span>
                        <span className="font-medium">{scanResults.health_analysis.caloric_density}</span>
                      </div>
                    )}
                    {scanResults.health_analysis.processing_level && (
                      <div className="flex justify-between">
                        <span className="text-gray-600">Processing Level:</span>
                        <span className="font-medium">{scanResults.health_analysis.processing_level}</span>
                      </div>
                    )}
                  </div>
                )}
              </div>
            </div>

            {/* Health Insights */}
            {scanResults.health_insights && (
              <div className="bg-white rounded-xl shadow-lg p-6">
                <h4 className="font-semibold text-gray-800 mb-4">💡 Health Insights & Recommendations</h4>
                
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  {/* Positive Aspects */}
                  {scanResults.health_insights.positive_aspects && scanResults.health_insights.positive_aspects.length > 0 && (
                    <div>
                      <h5 className="text-sm font-medium text-green-700 mb-2 flex items-center">
                        ✅ What's Great
                      </h5>
                      <ul className="space-y-1">
                        {scanResults.health_insights.positive_aspects.map((aspect, idx) => (
                          <li key={idx} className="text-sm text-gray-700 flex items-start">
                            <span className="text-green-500 mr-2">•</span>
                            {aspect}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}

                  {/* Areas for Improvement */}
                  {scanResults.health_insights.areas_for_improvement && scanResults.health_insights.areas_for_improvement.length > 0 && (
                    <div>
                      <h5 className="text-sm font-medium text-orange-700 mb-2 flex items-center">
                        ⚠️ Areas to Improve
                      </h5>
                      <ul className="space-y-1">
                        {scanResults.health_insights.areas_for_improvement.map((area, idx) => (
                          <li key={idx} className="text-sm text-gray-700 flex items-start">
                            <span className="text-orange-500 mr-2">•</span>
                            {area}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>

                {/* Recommendations */}
                {scanResults.health_insights.recommendations && scanResults.health_insights.recommendations.length > 0 && (
                  <div className="mt-4 p-4 bg-blue-50 rounded-lg">
                    <h5 className="text-sm font-medium text-blue-700 mb-2">🎯 Personalized Recommendations</h5>
                    <ul className="space-y-1">
                      {scanResults.health_insights.recommendations.map((rec, idx) => (
                        <li key={idx} className="text-sm text-blue-700 flex items-start">
                          <span className="text-blue-500 mr-2">→</span>
                          {rec}
                        </li>
                      ))}
                    </ul>
                  </div>
                )}

                {/* Portion Assessment */}
                {scanResults.health_insights.portion_assessment && (
                  <div className="mt-4 p-3 bg-gray-50 rounded-lg">
                    <h5 className="text-sm font-medium text-gray-700 mb-1">📏 Portion Assessment</h5>
                    <p className="text-sm text-gray-600">{scanResults.health_insights.portion_assessment}</p>
                  </div>
                )}
              </div>
            )}

            {/* Meal Context */}
            {scanResults.meal_context && (
              <div className="bg-white rounded-xl shadow-lg p-6">
                <h4 className="font-semibold text-gray-800 mb-4">🍽️ Meal Context</h4>
                
                <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                  {scanResults.meal_context.meal_type && (
                    <div className="text-center p-3 bg-purple-50 rounded">
                      <p className="font-semibold text-purple-700">{scanResults.meal_context.meal_type}</p>
                      <p className="text-gray-600">Meal Type</p>
                    </div>
                  )}
                  {scanResults.meal_context.cuisine_type && (
                    <div className="text-center p-3 bg-indigo-50 rounded">
                      <p className="font-semibold text-indigo-700">{scanResults.meal_context.cuisine_type}</p>
                      <p className="text-gray-600">Cuisine</p>
                    </div>
                  )}
                  {scanResults.meal_context.estimated_prep_time && (
                    <div className="text-center p-3 bg-teal-50 rounded">
                      <p className="font-semibold text-teal-700">{scanResults.meal_context.estimated_prep_time}</p>
                      <p className="text-gray-600">Prep Time</p>
                    </div>
                  )}
                  {scanResults.meal_context.complexity_level && (
                    <div className="text-center p-3 bg-pink-50 rounded">
                      <p className="font-semibold text-pink-700">{scanResults.meal_context.complexity_level}</p>
                      <p className="text-gray-600">Complexity</p>
                    </div>
                  )}
                </div>
              </div>
            )}

            {/* Analysis Notes */}
            {scanResults.analysis_notes && (
              <div className="bg-white rounded-xl shadow-lg p-6">
                <h4 className="font-semibold text-gray-800 mb-3">📝 AI Analysis Notes</h4>
                <div className="p-4 bg-gray-50 rounded-lg">
                  <p className="text-gray-700 text-sm leading-relaxed">{scanResults.analysis_notes}</p>
                </div>
              </div>
            )}

            {/* Analysis Message */}
            {scanResults.message && (
              <div className="bg-white rounded-xl shadow-lg p-6">
                <div className="p-4 bg-green-50 border border-green-200 rounded-lg">
                  <p className="text-green-800 text-sm font-medium">✅ {scanResults.message}</p>
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
};

export default MealScannerPage;