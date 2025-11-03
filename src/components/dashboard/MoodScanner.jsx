import React, { useState, useRef, useEffect } from 'react';
import { 
  Camera, 
  Smile, 
  Upload, 
  X, 
  Play, 
  Square, 
  RotateCcw, 
  Sparkles,
  Heart,
  TrendingUp,
  Clock,
  AlertCircle,
  CheckCircle,
  ArrowLeft
} from 'lucide-react';
import { analyzeEmotion, analyzeEmotionFromVideo, EMOTIONS, getEmotionRecommendations } from '../../services/emotionDetection';
import { analyzeMoodWithAgentix } from '../../services/agentixService';
import { formatTimestamp } from '../../utils/dateUtils';

const MoodScanner = () => {
  const [currentMode, setCurrentMode] = useState('select'); // 'select', 'camera', 'upload', 'results'
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [analysisResult, setAnalysisResult] = useState(null);
  const [error, setError] = useState(null);
  const [cameraStream, setCameraStream] = useState(null);
  const [isRecording, setIsRecording] = useState(false);
  const [capturedImage, setCapturedImage] = useState(null);
  
  const videoRef = useRef(null);
  const canvasRef = useRef(null);
  const fileInputRef = useRef(null);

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
      setError(null);
      const stream = await navigator.mediaDevices.getUserMedia({ 
        video: { 
          width: { ideal: 1280 },
          height: { ideal: 720 },
          facingMode: 'user'
        } 
      });
      
      setCameraStream(stream);
      if (videoRef.current) {
        videoRef.current.srcObject = stream;
        videoRef.current.play();
      }
      setCurrentMode('camera');
    } catch (error) {
      console.error('Error accessing camera:', error);
      let errorMessage = 'Unable to access camera. Please check permissions and ensure another app is not using it.';
      if (error.name === 'NotAllowedError') {
        errorMessage = 'Camera access was denied. Please grant permission in your browser settings and try again.';
      } else if (error.name === 'NotFoundError') {
        errorMessage = 'No camera was found on your device. Please connect a camera and try again.';
      } else if (error.name === 'NotReadableError') {
        errorMessage = 'The camera is currently in use by another application or a hardware error occurred.';
      }
      setError(errorMessage);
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
    if (videoRef.current && canvasRef.current) {
      const canvas = canvasRef.current;
      const video = videoRef.current;
      
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      
      const ctx = canvas.getContext('2d');
      ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
      
      const imageData = canvas.toDataURL('image/jpeg', 0.8);
      setCapturedImage(imageData);
      
      // Analyze the captured image
      analyzeImage(imageData);
    }
  };

  const analyzeImage = async (imageData) => {
    setIsAnalyzing(true);
    setError(null);
    
    try {
      const result = await analyzeMoodWithAgentix(imageData);
      
      if (result.success) {
        setAnalysisResult(result);
        setCurrentMode('results');
      } else {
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
    const file = event.target.files[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (e) => {
        const imageData = e.target.result;
        setCapturedImage(imageData);
        analyzeImage(imageData);
      };
      reader.readAsDataURL(file);
    }
  };

  const resetScanner = () => {
    setCurrentMode('select');
    setAnalysisResult(null);
    setError(null);
    setCapturedImage(null);
    setIsAnalyzing(false);
    if (cameraStream) {
      cameraStream.getTracks().forEach(track => track.stop());
      setCameraStream(null);
    }
  };

  const renderModeSelector = () => (
    <div className="space-y-6">
      <div className="text-center">
        <div className="w-16 h-16 bg-gradient-to-br from-primary to-secondary rounded-theme-xl flex items-center justify-center mx-auto mb-4">
          <Sparkles className="w-8 h-8 text-white" />
        </div>
        <h3 className="text-2xl font-bold text-text-primary mb-2">AI Mood Scanner</h3>
        <p className="text-text-secondary">Discover your current emotional state with advanced AI analysis</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <button
          onClick={startCamera}
          className="group p-6 bg-surface border border-surface-border rounded-theme-lg hover:bg-surface-hover hover:border-primary/30 transition-all duration-200 text-left"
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
          className="group p-6 bg-surface border border-surface-border rounded-theme-lg hover:bg-surface-hover hover:border-secondary/30 transition-all duration-200 text-left"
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
          <span>Back to Options</span>
        </button>
        <h3 className="text-xl font-bold text-text-primary">Camera View</h3>
        <button
          onClick={stopCamera}
          className="p-2 bg-surface-hover rounded-theme hover:bg-danger/10 hover:text-danger transition-colors"
        >
          <X className="w-5 h-5" />
        </button>
      </div>

      <div className="relative bg-surface-variant rounded-theme-lg overflow-hidden">
        <video
          ref={videoRef}
          autoPlay
          playsInline
          muted
          className="w-full h-64 md:h-80 object-cover"
        />
        <canvas ref={canvasRef} className="hidden" />
        
        {/* Camera overlay */}
        <div className="absolute inset-0 pointer-events-none">
          <div className="absolute top-4 left-4 right-4 flex justify-between items-start">
            <div className="bg-black/50 text-white px-3 py-1 rounded-theme-sm text-sm">
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-success rounded-full animate-pulse"></div>
                Live
              </div>
            </div>
          </div>
          
          {/* Face detection guide */}
          <div className="absolute inset-0 flex items-center justify-center">
            <div className="w-48 h-48 border-2 border-white/50 rounded-theme-xl"></div>
          </div>
        </div>
      </div>

      <div className="flex justify-center gap-4">
        <button
          onClick={capturePhoto}
          disabled={isAnalyzing}
          className="flex items-center gap-2 px-6 py-3 bg-primary hover:bg-primary-hover text-white rounded-theme-lg font-semibold transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        >
          <Camera className="w-5 h-5" />
          {isAnalyzing ? 'Analyzing...' : 'Capture & Analyze'}
        </button>
      </div>
    </div>
  );

  const renderResults = () => {
    if (!analysisResult) return null;

    const { analysis } = analysisResult;
    const recommendations = getEmotionRecommendations(analysis.primaryEmotion.id);

    return (
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <button
            onClick={() => setCurrentMode('select')}
            className="flex items-center gap-2 text-text-secondary hover:text-text-primary transition-colors"
          >
            <ArrowLeft className="w-5 h-5" />
            <span>Back to Options</span>
          </button>
          <h3 className="text-xl font-bold text-text-primary">Analysis Results</h3>
          <button
            onClick={resetScanner}
            className="p-2 bg-surface-hover rounded-theme hover:bg-primary/10 hover:text-primary transition-colors"
          >
            <RotateCcw className="w-5 h-5" />
          </button>
        </div>

        {/* Captured Image */}
        {capturedImage && (
          <div className="relative">
            <img
              src={capturedImage}
              alt="Captured for analysis"
              className="w-full h-48 object-cover rounded-theme-lg"
            />
            <div className="absolute top-4 right-4 bg-success text-white px-3 py-1 rounded-theme-sm text-sm flex items-center gap-2">
              <CheckCircle className="w-4 h-4" />
              Analyzed
            </div>
          </div>
        )}

        {/* Primary Emotion */}
        <div className="bg-gradient-to-br from-primary/5 to-secondary/5 rounded-theme-lg p-6 border border-primary/20">
          <div className="text-center">
            <div 
              className="w-20 h-20 rounded-full flex items-center justify-center mx-auto mb-4 text-4xl"
              style={{ backgroundColor: `${analysis.primaryEmotion.color}20` }}
            >
              {analysis.primaryEmotion.emoji}
            </div>
            <h4 className="text-2xl font-bold text-text-primary mb-2">
              You're feeling {analysis.primaryEmotion.label}
            </h4>
            <p className="text-text-secondary mb-4">{analysis.primaryEmotion.description}</p>
            <div className="flex items-center justify-center gap-2 text-sm text-text-tertiary">
              <TrendingUp className="w-4 h-4" />
              {typeof analysis.confidence === 'number' ? `${Math.round(analysis.confidence * 100)}%` : '0%'} confidence
            </div>
          </div>
        </div>

        {/* Secondary Emotions */}
        {analysis.secondaryEmotions && analysis.secondaryEmotions.length > 0 && (
          <div className="bg-surface rounded-theme-lg p-4 border border-surface-border">
            <h5 className="font-semibold text-text-primary mb-3">Other detected emotions:</h5>
            <div className="flex gap-3">
              {analysis.secondaryEmotions.map((emotion, index) => (
                <div key={index} className="flex items-center gap-2 text-sm">
                  <span className="text-lg">{emotion.emotion.emoji}</span>
                  <span className="text-text-secondary">
                    {emotion.emotion.label} ({Math.round(emotion.confidence * 100)}%)
                  </span>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Recommendations */}
        {recommendations && (
          <div className="space-y-4">
            <h5 className="font-semibold text-text-primary flex items-center gap-2">
              <Heart className="w-5 h-5 text-accent" />
              Personalized Recommendations
            </h5>
            
            <div className="grid gap-4">
              <div className="bg-surface rounded-theme-lg p-4 border border-surface-border">
                <h6 className="font-medium text-text-primary mb-2">Mood Boosters</h6>
                <ul className="space-y-1 text-sm text-text-secondary">
                  {recommendations.recommendations.map((rec, index) => (
                    <li key={index} className="flex items-start gap-2">
                      <span className="text-primary mt-1">•</span>
                      {rec}
                    </li>
                  ))}
                </ul>
              </div>

              <div className="bg-surface rounded-theme-lg p-4 border border-surface-border">
                <h6 className="font-medium text-text-primary mb-2">Suggested Activities</h6>
                <ul className="space-y-1 text-sm text-text-secondary">
                  {recommendations.activities.map((activity, index) => (
                    <li key={index} className="flex items-start gap-2">
                      <span className="text-secondary mt-1">•</span>
                      {activity}
                    </li>
                  ))}
                </ul>
              </div>

              <div className="bg-surface rounded-theme-lg p-4 border border-surface-border">
                <h6 className="font-medium text-text-primary mb-2">Nutrition Tips</h6>
                <ul className="space-y-1 text-sm text-text-secondary">
                  {recommendations.nutritionTips.map((tip, index) => (
                    <li key={index} className="flex items-start gap-2">
                      <span className="text-success mt-1">•</span>
                      {tip}
                    </li>
                  ))}
                </ul>
              </div>
            </div>
          </div>
        )}

        {/* Analysis Metadata */}
        <div className="bg-surface-variant rounded-theme p-3 text-xs text-text-tertiary">
          <div className="flex items-center justify-between">
            <span>Analysis completed at {formatTimestamp(analysisResult.timestamp)}</span>
            <span className="flex items-center gap-1">
              <Clock className="w-3 h-3" />
              {analysisResult.metadata?.processingTime || '1.5s'}
            </span>
          </div>
        </div>
      </div>
    );
  };

  const renderError = () => (
    <div className="text-center py-8">
      <div className="w-16 h-16 bg-danger/10 rounded-theme-xl flex items-center justify-center mx-auto mb-4">
        <AlertCircle className="w-8 h-8 text-danger" />
      </div>
      <h4 className="text-lg font-semibold text-text-primary mb-2">Analysis Error</h4>
      <p className="text-text-secondary mb-4">{error}</p>
      <button
        onClick={resetScanner}
        className="px-4 py-2 bg-primary hover:bg-primary-hover text-white rounded-theme transition-colors"
      >
        Try Again
      </button>
    </div>
  );

  const renderLoading = () => (
    <div className="text-center py-8">
      <div className="w-16 h-16 bg-primary/10 rounded-theme-xl flex items-center justify-center mx-auto mb-4">
        <Sparkles className="w-8 h-8 text-primary animate-pulse" />
      </div>
      <h4 className="text-lg font-semibold text-text-primary mb-2">Analyzing Your Mood</h4>
      <p className="text-text-secondary mb-4">Our AI is processing your image...</p>
      <div className="w-32 h-2 bg-surface-variant rounded-full mx-auto overflow-hidden">
        <div className="h-full bg-gradient-to-r from-primary to-secondary rounded-full animate-pulse"></div>
      </div>
    </div>
  );

  return (
    <div className="bg-white rounded-theme-xl p-6 shadow-theme border border-surface-border">
      {error && renderError()}
      {!error && isAnalyzing && renderLoading()}
      {!error && !isAnalyzing && currentMode === 'select' && renderModeSelector()}
      {!error && !isAnalyzing && currentMode === 'camera' && renderCameraView()}
      {!error && !isAnalyzing && currentMode === 'results' && renderResults()}
    </div>
  );
};

export default MoodScanner;