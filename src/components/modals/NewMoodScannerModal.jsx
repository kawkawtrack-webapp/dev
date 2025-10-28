import React, { useState, useRef, useEffect } from 'react';
import { 
  Heart, 
  Camera, 
  Smile, 
  X, 
  Upload, 
  Play, 
  Square, 
  RotateCcw, 
  Sparkles,
  TrendingUp,
  Clock,
  AlertCircle,
  CheckCircle,
  ArrowLeft
} from 'lucide-react';
import { analyzeEmotion, analyzeEmotionFromVideo, EMOTIONS, getEmotionRecommendations } from '../../services/emotionDetection';

const NewMoodScannerModal = ({ isOpen, onClose }) => {
  const [currentMode, setCurrentMode] = useState('select'); // 'select', 'camera', 'upload', 'emoji', 'results'
  const [selectedMood, setSelectedMood] = useState(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [analysisResult, setAnalysisResult] = useState(null);
  const [error, setError] = useState(null);
  const [cameraStream, setCameraStream] = useState(null);
  const [capturedImage, setCapturedImage] = useState(null);
  const [activeTab, setActiveTab] = useState('emoji');
  
  const videoRef = useRef(null);
  const canvasRef = useRef(null);
  const fileInputRef = useRef(null);

  const moods = [
    { id: 1, emoji: '😃', label: 'Very Happy' },
    { id: 2, emoji: '😊', label: 'Happy' },
    { id: 3, emoji: '😐', label: 'Neutral' },
    { id: 4, emoji: '☹️', label: 'Sad' },
    { id: 5, emoji: '😢', label: 'Very Sad' },
    { id: 6, emoji: '😡', label: 'Angry' }
  ];

  // Cleanup camera stream on unmount
  useEffect(() => {
    return () => {
      if (cameraStream) {
        cameraStream.getTracks().forEach(track => track.stop());
      }
    };
  }, [cameraStream]);

  const startCamera = async () => {
    try {
      console.log('Starting camera...');
      setError(null);
      const stream = await navigator.mediaDevices.getUserMedia({ 
        video: { 
          width: { ideal: 1280 },
          height: { ideal: 720 },
          facingMode: 'user'
        } 
      });
      
      console.log('Camera stream obtained:', stream);
      setCameraStream(stream);
      if (videoRef.current) {
        videoRef.current.srcObject = stream;
        videoRef.current.play();
        console.log('Video element set up successfully');
      }
      setCurrentMode('camera');
      setError(null);
    } catch (error) {
      console.error('Error accessing camera:', error);
      setError('Unable to access camera. Please check permissions and ensure you\'re using HTTPS or localhost.');
    }
  };

  const stopCamera = () => {
    if (cameraStream) {
      cameraStream.getTracks().forEach(track => track.stop());
      setCameraStream(null);
    }
    setCurrentMode('select');
    setCapturedImage(null);
  };

  const capturePhoto = () => {
    console.log('Capture photo clicked');
    if (videoRef.current && canvasRef.current) {
      const canvas = canvasRef.current;
      const video = videoRef.current;
      
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      
      const ctx = canvas.getContext('2d');
      ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
      
      const imageData = canvas.toDataURL('image/jpeg', 0.8);
      console.log('Photo captured, image data length:', imageData.length);
      setCapturedImage(imageData);
      
      // Analyze the captured image
      analyzeImage(imageData);
    } else {
      console.error('Video or canvas reference not available');
      setError('Camera not ready. Please try again.');
    }
  };

  const analyzeImage = async (imageData) => {
    console.log('Starting image analysis...');
    setIsAnalyzing(true);
    setError(null);
    
    try {
      console.log('Calling analyzeEmotion with image data length:', imageData.length);
      const result = await analyzeEmotion(imageData);
      console.log('Analysis result:', result);
      
      if (result.success) {
        console.log('Analysis successful, showing results');
        setAnalysisResult(result);
        setCurrentMode('results');
      } else {
        console.error('Analysis failed:', result.error);
        setError(result.error || 'Analysis failed. Please try again.');
      }
    } catch (error) {
      console.error('Analysis error:', error);
      setError('Something went wrong during analysis. Please try again.');
    } finally {
      setIsAnalyzing(false);
    }
  };

  const handleFileUpload = (event) => {
    console.log('File upload triggered');
    const file = event.target.files[0];
    if (file) {
      console.log('File selected:', file.name, file.type, file.size);
      const reader = new FileReader();
      reader.onload = (e) => {
        const imageData = e.target.result;
        console.log('File read successfully, image data length:', imageData.length);
        setCapturedImage(imageData);
        analyzeImage(imageData);
      };
      reader.onerror = (error) => {
        console.error('File read error:', error);
        setError('Failed to read file. Please try again.');
      };
      reader.readAsDataURL(file);
    } else {
      console.log('No file selected');
    }
  };

  const resetScanner = () => {
    setCurrentMode('select');
    setAnalysisResult(null);
    setError(null);
    setCapturedImage(null);
    setIsAnalyzing(false);
    setSelectedMood(null);
    if (cameraStream) {
      cameraStream.getTracks().forEach(track => track.stop());
      setCameraStream(null);
    }
  };

  const handleEmojiSubmit = () => {
    if (selectedMood) {
      const moodData = moods.find(m => m.id === selectedMood);
      const emotionRecommendations = getEmotionRecommendations(moodData.label.toLowerCase().replace(' ', '_'));
      setAnalysisResult({
        success: true,
        emotion: moodData.label.toLowerCase().replace(' ', '_'),
        confidence: 0.95,
        recommendations: emotionRecommendations?.recommendations || []
      });
      setCurrentMode('results');
    }
  };

  if (!isOpen) return null;

  const renderModeSelector = () => (
    <div className="space-y-6">
      <div className="text-center">
        <div className="w-16 h-16 bg-gradient-to-br from-primary to-secondary rounded-theme-xl flex items-center justify-center mx-auto mb-4">
          <Sparkles className="w-8 h-8 text-white" />
        </div>
        <h3 className="text-2xl font-bold text-text-primary mb-2">AI Mood Scanner</h3>
        <p className="text-text-secondary">Discover your current emotional state with advanced AI analysis</p>
      </div>

      {isAnalyzing && (
        <div className="mb-4 p-3 bg-primary/10 border border-primary/20 rounded-theme flex items-center justify-center gap-3">
          <div className="w-4 h-4 border-2 border-primary/30 border-t-primary rounded-full animate-spin"></div>
          <span className="text-primary text-sm font-medium">Processing your mood scan...</span>
        </div>
      )}

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <button
          onClick={startCamera}
          disabled={isAnalyzing}
          className="group p-6 bg-surface border border-surface-border rounded-theme-lg hover:bg-surface-hover hover:border-primary/30 transition-all duration-200 text-left disabled:opacity-50 disabled:cursor-not-allowed"
        >
          <div className="flex items-center gap-4 mb-3">
            <div className="w-12 h-12 bg-primary/10 rounded-theme flex items-center justify-center group-hover:bg-primary/20 transition-colors">
              <Camera className="w-6 h-6 text-primary" />
            </div>
            <div>
              <h4 className="font-semibold text-text-primary">Use Camera</h4>
              <p className="text-sm text-text-secondary">Real-time emotion detection</p>
            </div>
          </div>
          <p className="text-xs text-text-tertiary">Capture a photo using your device camera for instant mood analysis</p>
        </button>

        <button
          onClick={() => fileInputRef.current?.click()}
          disabled={isAnalyzing}
          className="group p-6 bg-surface border border-surface-border rounded-theme-lg hover:bg-surface-hover hover:border-secondary/30 transition-all duration-200 text-left disabled:opacity-50 disabled:cursor-not-allowed"
        >
          <div className="flex items-center gap-4 mb-3">
            <div className="w-12 h-12 bg-secondary/10 rounded-theme flex items-center justify-center group-hover:bg-secondary/20 transition-colors">
              <Upload className="w-6 h-6 text-secondary" />
            </div>
            <div>
              <h4 className="font-semibold text-text-primary">Upload Photo</h4>
              <p className="text-sm text-text-secondary">Analyze existing image</p>
            </div>
          </div>
          <p className="text-xs text-text-tertiary">Upload a photo from your device for detailed emotion analysis</p>
        </button>

        <button
          onClick={() => setCurrentMode('emoji')}
          disabled={isAnalyzing}
          className="group p-6 bg-surface border border-surface-border rounded-theme-lg hover:bg-surface-hover hover:border-warning/30 transition-all duration-200 text-left disabled:opacity-50 disabled:cursor-not-allowed"
        >
          <div className="flex items-center gap-4 mb-3">
            <div className="w-12 h-12 bg-warning/10 rounded-theme flex items-center justify-center group-hover:bg-warning/20 transition-colors">
              <Smile className="w-6 h-6 text-warning" />
            </div>
            <div>
              <h4 className="font-semibold text-text-primary">Choose Emoji</h4>
              <p className="text-sm text-text-secondary">Manual mood selection</p>
            </div>
          </div>
          <p className="text-xs text-text-tertiary">Select your mood manually from our emoji collection</p>
        </button>
      </div>

      <input
        ref={fileInputRef}
        type="file"
        accept="image/*"
        onChange={handleFileUpload}
        className="hidden"
      />
    </div>
  );

  const renderCameraView = () => (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <button
          onClick={() => setCurrentMode('select')}
          className="flex items-center gap-2 text-text-secondary hover:text-text-primary transition-colors"
        >
          <ArrowLeft className="w-5 h-5" />
          <span>Back</span>
        </button>
        <h3 className="text-xl font-semibold text-text-primary">Camera Mood Detection</h3>
        <button
          onClick={stopCamera}
          className="text-text-secondary hover:text-text-primary transition-colors"
        >
          <X className="w-5 h-5" />
        </button>
      </div>

      {error && (
        <div className="p-4 bg-error/10 border border-error/20 rounded-theme flex items-center gap-3">
          <AlertCircle className="w-5 h-5 text-error" />
          <span className="text-error text-sm">{error}</span>
        </div>
      )}

      <div className="relative bg-surface rounded-theme-lg overflow-hidden">
        <video
          ref={videoRef}
          className="w-full h-64 object-cover"
          playsInline
          muted
        />
        <canvas ref={canvasRef} className="hidden" />
        
        {isAnalyzing && (
          <div className="absolute inset-0 bg-black/50 flex items-center justify-center">
            <div className="text-center">
              <div className="w-12 h-12 border-4 border-white/30 border-t-white rounded-full animate-spin mx-auto mb-3"></div>
              <p className="text-white font-medium">Analyzing your mood...</p>
            </div>
          </div>
        )}
      </div>

      <div className="flex gap-3">
        <button
          onClick={capturePhoto}
          disabled={isAnalyzing}
          className="flex-1 py-3 px-6 bg-primary text-white rounded-theme font-semibold hover:bg-primary/90 disabled:opacity-50 disabled:cursor-not-allowed transition-colors flex items-center justify-center gap-2"
        >
          <Camera className="w-5 h-5" />
          Capture & Analyze
        </button>
        <button
          onClick={resetScanner}
          className="py-3 px-6 bg-surface border border-surface-border text-text-secondary rounded-theme hover:bg-surface-hover transition-colors"
        >
          <RotateCcw className="w-5 h-5" />
        </button>
      </div>
    </div>
  );

  const renderEmojiSelection = () => (
    <div className="space-y-6">
      <div className="text-center">
        <h3 className="text-xl font-semibold text-text-primary">Choose Your Mood</h3>
      </div>

      <div className="text-center">
        <p className="text-text-secondary mb-6">Select the emoji that best represents how you're feeling right now</p>
        <div className="grid grid-cols-2 md:grid-cols-3 gap-4 mb-6">
          {moods.map(mood => (
            <button
              key={mood.id}
              onClick={() => setSelectedMood(mood.id)}
              className={`p-6 rounded-xl border-2 transition-all hover:shadow-md ${
                selectedMood === mood.id 
                  ? 'border-primary bg-primary/10 shadow-md' 
                  : 'border-surface-border bg-surface hover:border-primary/30'
              }`}
            >
              <div className="text-4xl mb-3">{mood.emoji}</div>
              <div className="font-semibold text-text-primary text-sm">{mood.label}</div>
            </button>
          ))}
        </div>
      </div>

      <div className="flex gap-4">
        <button
          onClick={() => setCurrentMode('select')}
          className="flex-1 py-3 px-6 border-2 border-surface-border text-text-secondary rounded-theme hover:bg-surface-hover transition-colors"
        >
          Cancel
        </button>
        <button 
          onClick={handleEmojiSubmit}
          disabled={!selectedMood}
          className="flex-1 py-3 px-6 bg-primary text-white rounded-theme font-semibold hover:bg-primary/90 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
        >
          Continue
        </button>
      </div>
    </div>
  );

  const renderResults = () => (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h3 className="text-xl font-semibold text-text-primary">Mood Analysis Results</h3>
        <button
          onClick={resetScanner}
          className="text-text-secondary hover:text-text-primary transition-colors"
        >
          <RotateCcw className="w-5 h-5" />
        </button>
      </div>

      {analysisResult && (
        <>
          <div className="bg-success/10 border border-success/20 rounded-theme-lg p-6">
            <div className="flex items-center gap-3 mb-4">
              <CheckCircle className="w-6 h-6 text-success" />
              <h4 className="text-lg font-semibold text-success">Analysis Complete</h4>
            </div>
            
            <div className="grid grid-cols-2 gap-4 mb-4">
              <div className="text-center">
                <p className="text-sm text-text-secondary mb-1">Detected Emotion</p>
                <p className="text-2xl font-bold text-success capitalize">{analysisResult.emotion?.replace('_', ' ')}</p>
              </div>
              <div className="text-center">
                <p className="text-sm text-text-secondary mb-1">Confidence</p>
                <p className="text-2xl font-bold text-success">{Math.round(analysisResult.confidence * 100)}%</p>
              </div>
            </div>

            {analysisResult.recommendations && (
              <div className="bg-surface rounded-theme p-4">
                <h5 className="font-semibold text-text-primary mb-2 flex items-center gap-2">
                  <Sparkles className="text-warning" />
                  Personalized Recommendations
                </h5>
                <ul className="space-y-2 text-sm text-text-secondary">
                  {analysisResult.recommendations.map((rec, index) => (
                    <li key={index} className="flex items-start gap-2">
                      <span className="text-primary mt-1">•</span>
                      <span>{rec}</span>
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </div>

          <div className="flex gap-4">
            <button
              onClick={resetScanner}
              className="flex-1 py-3 px-6 border-2 border-surface-border text-text-secondary rounded-theme hover:bg-surface-hover transition-colors"
            >
              Scan Again
            </button>
            <button 
              onClick={() => {
                // Save mood logic here
                onClose();
              }}
              className="flex-1 py-3 px-6 bg-success text-white rounded-theme font-semibold hover:bg-success/90 transition-colors"
            >
              Save Mood
            </button>
          </div>
        </>
      )}
    </div>
  );

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-xl shadow-sm border max-w-2xl w-full max-h-[90vh] overflow-y-auto">
        {/* Modal Header */}
        <div className="flex items-center justify-between p-6 border-b border-gray-100">
          <div className="flex items-center gap-3">
            <button 
              onClick={currentMode === 'select' ? onClose : () => setCurrentMode('select')}
              className="w-8 h-8 bg-gray-100 hover:bg-gray-200 rounded-full flex items-center justify-center transition-colors mr-2"
              title={currentMode === 'select' ? 'Close modal' : 'Back to options'}
            >
              <ArrowLeft className="w-5 h-5 text-gray-600" />
            </button>
            <div className="w-10 h-10 bg-orange-100 rounded-full flex items-center justify-center">
              <Heart className="w-6 h-6 text-orange-500" />
            </div>
            <div>
              <h2 className="text-2xl font-bold text-blue-900">Log Your Mood</h2>
            </div>
          </div>
          <button 
            onClick={onClose}
            className="w-8 h-8 bg-gray-100 hover:bg-gray-200 rounded-full flex items-center justify-center transition-colors"
          >
            <X className="w-5 h-5 text-gray-600" />
          </button>
        </div>

        <div className="p-6">
          {/* Error Display */}
          {error && (
            <div className="p-4 bg-error/10 border border-error/20 rounded-theme flex items-center gap-3 mb-6">
              <AlertCircle className="w-5 h-5 text-error" />
              <span className="text-error text-sm">{error}</span>
            </div>
          )}

          {/* Mode-based rendering */}
          {currentMode === 'select' && renderModeSelector()}
          {currentMode === 'camera' && renderCameraView()}
          {currentMode === 'emoji' && renderEmojiSelection()}
          {currentMode === 'results' && renderResults()}
        </div>
      </div>
    </div>
  );
};

export default NewMoodScannerModal;