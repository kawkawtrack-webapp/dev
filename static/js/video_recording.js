(function () {
  // Wait for DOM to be ready
  document.addEventListener('DOMContentLoaded', function () {
    console.log('Video recording module initializing...');

    // Get DOM elements
    const video = document.getElementById('video');
    const canvas = document.getElementById('canvas');
    const snap = document.getElementById('snap');
    const result = document.getElementById('result');
    const webcamStatus = document.getElementById('webcamStatus');
    const retryButton = document.getElementById('retryWebcam');

    // Video recording elements
    const startRecordBtn = document.getElementById('startRecord');
    const stopRecordBtn = document.getElementById('stopRecord');
    const recordingStatus = document.getElementById('recordingStatus');
    const recordingTimer = document.getElementById('recordingTimer');
    const recordedVideoContainer = document.getElementById('recordedVideoContainer');
    const recordedVideo = document.getElementById('recordedVideo');
    const downloadVideoBtn = document.getElementById('downloadVideo');
    const analyzeVideoBtn = document.getElementById('analyzeVideo');
    const saveVideoBtn = document.getElementById('saveVideo');

    // Captured image elements
    const capturedImageContainer = document.getElementById('capturedImageContainer');
    const capturedImage = document.getElementById('capturedImage');
    const downloadImageBtn = document.getElementById('downloadImage');
    const analyzeImageBtn = document.getElementById('analyzeImage');

    // Analysis elements
    const analysisResults = document.getElementById('analysisResults');
    const analysisDetails = document.getElementById('analysisDetails');
    const videoInfo = document.getElementById('videoInfo');

    // Control elements
    const qualitySelect = document.getElementById('qualitySelect');
    const maxTimeSelect = document.getElementById('maxTimeSelect');
    const autoAnalyze = document.getElementById('autoAnalyze');
    const clearAllBtn = document.getElementById('clearAll');

    // Check if required elements exist
    if (!video || !canvas || !snap) {
      console.error('Required webcam elements not found');
      return;
    }

    // initial disabled state for recording until webcam ready
    if (startRecordBtn) startRecordBtn.disabled = true;

    // Global variables
    let currentStream = null;
    let isWebcamReady = false;
    let mediaRecorder = null;
    let recordedChunks = [];
    let lastRecordedBlob = null;
    let recordingStartTime = null;
    let recordingTimerInterval = null;
    let maxRecordingTime = 30; // seconds

    // Utility functions
    function getCSRF() {
      const el = document.querySelector('[name=csrfmiddlewaretoken]');
      if (el) return el.value;
      // Fallback to cookie (common Django setup)
      const name = 'csrftoken';
      const match = document.cookie.match(new RegExp('(^|;)\\s*' + name + '\\s*=\\s*([^;]+)'));
      return match ? match.pop() : '';
    }

    function updateStatus(message, type = 'info') {
      if (webcamStatus) {
        const icon = type === 'success' ? '✓' : type === 'error' ? '⚠' : 'ℹ';
        const colorClass = type === 'success' ? 'text-success' : type === 'error' ? 'text-danger' : 'text-muted';
        webcamStatus.innerHTML = `<small class="${colorClass}">${icon} ${message}</small>`;
      }
    }

    function showRetryButton(show = true) {
      if (retryButton) {
        retryButton.style.display = show ? 'inline-block' : 'none';
      }
    }

    function formatTime(seconds) {
      const mins = Math.floor(seconds / 60);
      const secs = seconds % 60;
      return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
    }

    function updateRecordingTimer() {
      if (recordingStartTime) {
        const elapsed = Math.floor((Date.now() - recordingStartTime) / 1000);
        if (recordingTimer) {
          recordingTimer.textContent = formatTime(elapsed);
        }

        // Auto-stop if max time reached
        if (elapsed >= maxRecordingTime) {
          stopRecording();
        }
      }
    }

    // Webcam initialization
    // Enhanced debug logs for webcam initialization
    async function initWebcam() {
      try {
        console.debug('Initializing webcam...');
        updateStatus('Initializing HD webcam...', 'info');

        // Check browser support
        if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
          throw new Error('getUserMedia is not supported in this browser');
        }

        // Check HTTPS requirement
        if (location.protocol !== 'https:' && location.hostname !== 'localhost' && location.hostname !== '127.0.0.1') {
          throw new Error('Webcam requires HTTPS or localhost');
        }

        console.debug('Requesting HD webcam access...');

        // Stop any existing stream
        if (currentStream) {
          currentStream.getTracks().forEach(track => track.stop());
          console.debug('Stopped existing webcam stream');
        }

        // Get quality settings
        const quality = qualitySelect ? qualitySelect.value : '720p';
        console.debug('Selected quality:', quality);

        let videoConstraints = {
          facingMode: 'user',
          frameRate: { ideal: 30, max: 60 }
        };

        // Set resolution based on quality
        switch (quality) {
          case '1080p':
            videoConstraints.width = { ideal: 1920, min: 1280 };
            videoConstraints.height = { ideal: 1080, min: 720 };
            break;
          case '720p':
            videoConstraints.width = { ideal: 1280, min: 640 };
            videoConstraints.height = { ideal: 720, min: 480 };
            break;
          case '480p':
            videoConstraints.width = { ideal: 640, min: 480 };
            videoConstraints.height = { ideal: 480, min: 360 };
            break;
        }

        console.debug('Video constraints:', videoConstraints);

        // Try HD settings first, fallback to basic if needed
        let stream;
        try {
          stream = await navigator.mediaDevices.getUserMedia({
            video: videoConstraints,
            audio: true // Enable audio for video recording
          });
          console.debug('HD webcam access granted');
        } catch (hdError) {
          console.warn('HD settings failed, trying standard settings...', hdError);
          stream = await navigator.mediaDevices.getUserMedia({
            video: {
              width: { ideal: 640, min: 320 },
              height: { ideal: 480, min: 240 },
              facingMode: 'user',
              frameRate: { ideal: 30, max: 60 }
            },
            audio: true
          });
          console.debug('Standard webcam access granted');
        }

        currentStream = stream;

        // Set video properties before assigning stream
        video.style.display = 'block';
        video.style.backgroundColor = '#000';
        video.srcObject = stream;

        // Wait for video to be ready with multiple event listeners
        const handleVideoReady = () => {
          console.debug('Video ready, dimensions:', video.videoWidth, 'x', video.videoHeight);
          video.play().then(() => {
            isWebcamReady = true;
            updateStatus('HD Webcam ready - Start recording or capture photo', 'success');
            showRetryButton(false);
            snap.style.display = 'block';
            if (startRecordBtn) { startRecordBtn.style.display = 'inline-block'; startRecordBtn.disabled = false; }
          }).catch(playError => {
            console.error('Video play failed:', playError);
            updateStatus('Video playback failed', 'error');
          });
        };

        // Multiple event listeners to ensure video loads
        video.onloadedmetadata = handleVideoReady;
        video.oncanplay = handleVideoReady;
        video.onloadeddata = handleVideoReady;

        // Additional error handling
        video.onerror = (e) => {
          console.error('Video error:', e);
          updateStatus('Video display error', 'error');
        };

      } catch (error) {
        console.error('Webcam initialization failed:', error);
        isWebcamReady = false;

        let errorMessage = 'Webcam not available';
        if (error.name === 'NotAllowedError') {
          errorMessage = 'Camera permission denied. Please allow camera access and refresh.';
        } else if (error.name === 'NotFoundError') {
          errorMessage = 'No camera found on this device.';
        } else if (error.name === 'NotSupportedError') {
          errorMessage = 'Camera not supported in this browser.';
        } else if (error.message.includes('HTTPS')) {
          errorMessage = 'Camera requires HTTPS or localhost.';
        } else {
          errorMessage = `Camera error: ${error.message}`;
        }

        updateStatus(errorMessage, 'error');
        showRetryButton(true);

        // Hide webcam elements
        video.style.display = 'none';
        snap.style.display = 'none';
        if (startRecordBtn) { startRecordBtn.style.display = 'none'; startRecordBtn.disabled = true; }
      }
    }

    // Start video recording
    function startRecording() {
      if (!isWebcamReady || !currentStream) {
        updateStatus('Webcam not ready for recording', 'error');
        return;
      }

      try {
        // Get max recording time
        maxRecordingTime = maxTimeSelect ? parseInt(maxTimeSelect.value) : 30;

        // Initialize MediaRecorder
        const options = {
          mimeType: 'video/webm;codecs=vp9,opus',
          videoBitsPerSecond: 2500000 // 2.5 Mbps
        };

        // Fallback options if VP9 not supported
        if (!MediaRecorder.isTypeSupported(options.mimeType)) {
          options.mimeType = 'video/webm;codecs=vp8,opus';
        }
        if (!MediaRecorder.isTypeSupported(options.mimeType)) {
          options.mimeType = 'video/webm';
        }
        if (!MediaRecorder.isTypeSupported(options.mimeType)) {
          options.mimeType = 'video/mp4';
        }

        mediaRecorder = new MediaRecorder(currentStream, options);
        recordedChunks = [];

        mediaRecorder.ondataavailable = (event) => {
          if (event.data.size > 0) {
            recordedChunks.push(event.data);
          }
        };

        mediaRecorder.onstop = () => {
          const blob = new Blob(recordedChunks, { type: mediaRecorder.mimeType });
          lastRecordedBlob = blob;
          const url = URL.createObjectURL(blob);

          if (recordedVideo) {
            recordedVideo.src = url;
            recordedVideoContainer.style.display = 'block';
          }

          // Update video info
          if (videoInfo) {
            const duration = Math.floor((Date.now() - recordingStartTime) / 1000);
            const size = (blob.size / 1024 / 1024).toFixed(2);
            videoInfo.textContent = `Duration: ${formatTime(duration)} | Size: ${size} MB | Format: ${mediaRecorder.mimeType}`;
          }

          // Auto-analyze if enabled
          if (autoAnalyze && autoAnalyze.checked) {
            analyzeVideo(blob);
          }
          updateStatus('Video recording completed!', 'success');

          // Upload video to server for storage
          try {
            const form = new FormData();
            form.append('video', blob, `recording_${Date.now()}.webm`);

            fetch('/upload-video/', {
              method: 'POST',
              body: form,
              headers: { 'X-CSRFToken': getCSRF() }
            }).then(r => r.json()).then(json => {
              if (json && json.success) {
                updateStatus('Video uploaded to server', 'success');
                if (videoInfo) videoInfo.textContent += ` | Saved: ${json.url}`;
              } else {
                console.warn('Video upload failed', json);
                updateStatus('Video upload failed', 'error');
              }
            }).catch(err => {
              console.error('Upload failed', err);
              updateStatus('Video upload failed', 'error');
            });
          } catch (err) {
            console.warn('Video upload exception', err);
          }
        };

        // Start recording
        mediaRecorder.start(1000); // Collect data every second
        recordingStartTime = Date.now();

        // Update UI
        if (startRecordBtn) startRecordBtn.style.display = 'none';
        if (stopRecordBtn) stopRecordBtn.style.display = 'inline-block';
        if (recordingStatus) recordingStatus.style.display = 'block';
        if (snap) snap.disabled = true;

        // Start timer
        recordingTimerInterval = setInterval(updateRecordingTimer, 1000);

        updateStatus('Recording started...', 'info');

      } catch (error) {
        console.error('Failed to start recording:', error);
        updateStatus(`Recording failed: ${error.message}`, 'error');
      }
    }

    // Stop video recording
    function stopRecording() {
      if (mediaRecorder && mediaRecorder.state === 'recording') {
        mediaRecorder.stop();

        // Update UI
        if (startRecordBtn) startRecordBtn.style.display = 'inline-block';
        if (stopRecordBtn) stopRecordBtn.style.display = 'none';
        if (recordingStatus) recordingStatus.style.display = 'none';
        if (snap) snap.disabled = false;

        // Stop timer
        if (recordingTimerInterval) {
          clearInterval(recordingTimerInterval);
          recordingTimerInterval = null;
        }

        updateStatus('Stopping recording...', 'info');
      }
    }

    // Capture and save image
    async function captureAndSave() {
      if (!isWebcamReady || !currentStream) {
        throw new Error('Webcam not ready');
      }

      try {
        // Disable capture button
        snap.disabled = true;
        snap.textContent = 'Capturing...';

        // Capture image from video
        const ctx = canvas.getContext('2d');
        ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

        // Convert to blob for upload
        const dataUrl = canvas.toDataURL('image/jpeg', 0.9);

        console.log('Image captured, sending to server...');
        updateStatus('Processing captured image...', 'info');

        // Send to server for analysis and saving
        const response = await sendImageToServer(dataUrl);

        if (response.success) {
          console.log('Image saved and analyzed successfully');
          updateStatus('Photo captured and saved!', 'success');

          // Display the captured image
          displayCapturedImage(response.image_url, response.analysis);

          // Show analysis results
          showAnalysisResults(response.analysis);

        } else {
          throw new Error(response.error || 'Failed to save image');
        }

      } catch (error) {
        console.error('Capture failed:', error);
        updateStatus(`Capture failed: ${error.message}`, 'error');
        result.style.display = 'block';
        result.className = 'mt-3 alert alert-danger';
        result.innerText = `Capture failed: ${error.message}`;
      } finally {
        // Re-enable capture button
        snap.disabled = false;
        snap.textContent = 'Capture Photo';
      }
    }

    // Send image to server
    async function sendImageToServer(dataUrl) {
      const formData = new FormData();
      formData.append('image_data', dataUrl);
      formData.append('source', 'webcam');

      const response = await fetch('/analyze/', {
        method: 'POST',
        body: formData,
        headers: {
          'X-CSRFToken': getCSRF()
        }
      });

      if (!response.ok) {
        throw new Error(`Server error: ${response.status} ${response.statusText}`);
      }

      return await response.json();
    }

    // Display captured image
    function displayCapturedImage(imageUrl, analysis) {
      if (capturedImage) {
        capturedImage.src = imageUrl;
        capturedImageContainer.style.display = 'block';
      }
    }

    // Show analysis results
    function showAnalysisResults(analysis) {
      analysisResults.style.display = 'block';

      if (analysisDetails) {
        analysisDetails.innerHTML = `
          <div class="alert alert-success">
            <strong>Analysis Complete!</strong><br>
            <strong>Dominant Emotion:</strong> ${analysis.dominant_emotion}<br>
            <strong>Confidence:</strong> ${analysis.score}%<br>
            <small class="text-muted">Image analyzed successfully</small>
          </div>
        `;
      }

      // Show charts if raw data available
      if (analysis.raw) {
        renderAnalysisCharts(analysis.raw);
      }
    }

    // Render analysis charts
    function renderAnalysisCharts(raw) {
      try {
        const EMOTIONS = ['happy', 'sad', 'neutral', 'angry', 'surprise', 'fear', 'disgust'];
        const labels = EMOTIONS.map(l => l.charAt(0).toUpperCase() + l.slice(1));
        const values = EMOTIONS.map(k => parseFloat((raw && raw[k]) ? raw[k] : 0));
        const colors = ['#198754', '#6c757d', '#0d6efd', '#dc3545', '#fd7e14', '#6f42c1', '#20c997'];

        // Pie Chart
        const pieCtx = document.getElementById('analysisPieChart').getContext('2d');
        if (window.analysisPieChart) window.analysisPieChart.destroy();

        window.analysisPieChart = new Chart(pieCtx, {
          type: 'pie',
          data: {
            labels: labels,
            datasets: [{
              data: values,
              backgroundColor: colors.slice(0, labels.length),
              borderColor: '#fff',
              borderWidth: 2
            }]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
              legend: {
                position: 'bottom',
                labels: {
                  padding: 15,
                  usePointStyle: true,
                  font: { size: 10 }
                }
              },
              tooltip: {
                callbacks: {
                  label: function (context) {
                    return context.label + ': ' + context.parsed + '%';
                  }
                }
              }
            }
          }
        });

        // Bar Chart
        const barCtx = document.getElementById('analysisBarChart').getContext('2d');
        if (window.analysisBarChart) window.analysisBarChart.destroy();

        window.analysisBarChart = new Chart(barCtx, {
          type: 'bar',
          data: {
            labels: labels,
            datasets: [{
              label: 'Emotion Distribution (%)',
              data: values,
              backgroundColor: colors.slice(0, labels.length),
              borderColor: colors.slice(0, labels.length),
              borderWidth: 1
            }]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
              legend: {
                display: false
              },
              tooltip: {
                callbacks: {
                  label: function (context) {
                    return context.label + ': ' + context.parsed.y + '%';
                  }
                }
              }
            },
            scales: {
              y: {
                beginAtZero: true,
                max: 100,
                ticks: {
                  callback: function (value) {
                    return value + '%';
                  }
                }
              }
            }
          }
        });
      } catch (error) {
        console.error('Failed to render analysis charts:', error);
      }
    }

    // Download video
    function downloadVideo() {
      if (recordedVideo && recordedVideo.src) {
        const a = document.createElement('a');
        a.href = recordedVideo.src;
        a.download = `emotion_video_${new Date().toISOString().slice(0, 19).replace(/:/g, '-')}.webm`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
      }
    }

    // Download image
    function downloadImage() {
      if (capturedImage && capturedImage.src) {
        const a = document.createElement('a');
        a.href = capturedImage.src;
        a.download = `emotion_photo_${new Date().toISOString().slice(0, 19).replace(/:/g, '-')}.jpg`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
      }
    }

    // Analyze video by sampling frames and POSTing to server-side analyze-only endpoint
    async function analyzeVideo(blob) {
      try {
        updateStatus('Analyzing video (sampling frames)...', 'info');

        // Create an object URL for the blob and load into an offscreen video element
        const url = URL.createObjectURL(blob);
        const off = document.createElement('video');
        off.src = url;
        off.muted = true;
        off.playsInline = true;

        await off.play().catch(() => { });

        // Wait for metadata to know duration
        await new Promise((resolve) => {
          if (off.readyState >= 2) return resolve();
          off.onloadedmetadata = () => resolve();
        });

        const duration = off.duration || 0;
        // Decide number of samples (min 3, max 12) based on duration
        const samples = Math.min(12, Math.max(3, Math.ceil(duration)));
        const times = [];
        for (let i = 0; i < samples; i++) {
          times.push((i + 0.5) * (duration / samples));
        }

        // helper to capture a frame at a given time and return dataURL
        const captureFrame = (time) => new Promise((resolve, reject) => {
          off.currentTime = Math.max(0, Math.min(time, duration - 0.001));
          const onSeek = () => {
            try {
              const tmp = document.createElement('canvas');
              tmp.width = off.videoWidth || 640;
              tmp.height = off.videoHeight || 360;
              const ctx = tmp.getContext('2d');
              ctx.drawImage(off, 0, 0, tmp.width, tmp.height);
              const dataUrl = tmp.toDataURL('image/jpeg', 0.85);
              resolve(dataUrl);
            } catch (err) {
              reject(err);
            }
          };
          off.addEventListener('seeked', onSeek, { once: true });
        });

        const aggregated = { happy: 0, sad: 0, neutral: 0, angry: 0, surprise: 0, fear: 0, disgust: 0 };
        let validCount = 0;

        for (const t of times) {
          try {
            const frameData = await captureFrame(t);
            // POST single frame to analyze-only endpoint
            const form = new FormData();
            form.append('image_data', frameData);
            form.append('source', 'video-sample');

            const resp = await fetch('/analyze-only/', {
              method: 'POST',
              body: form,
              headers: { 'X-CSRFToken': getCSRF() }
            });

            if (!resp.ok) {
              console.warn('Frame analysis failed', resp.status);
              continue;
            }

            const json = await resp.json();
            if (json && json.success && json.analysis && json.analysis.raw) {
              validCount++;
              const raw = json.analysis.raw;
              for (const k of Object.keys(aggregated)) {
                aggregated[k] += parseFloat(raw[k] || 0);
              }
            }
          } catch (err) {
            console.warn('Failed to analyze frame at', t, err);
          }
        }

        if (validCount === 0) {
          updateStatus('No valid frames analyzed', 'error');
          return;
        }

        // Compute averages
        const averaged = {};
        for (const k of Object.keys(aggregated)) {
          averaged[k] = Math.round((aggregated[k] / validCount) * 10) / 10; // one decimal
        }

        // Determine dominant emotion
        let dominant = null;
        let best = -1;
        for (const k of Object.keys(averaged)) {
          if (averaged[k] > best) { best = averaged[k]; dominant = k; }
        }

        // Build analysis object matching other flows
        const analysis = { dominant_emotion: dominant, score: best, raw: averaged };

        // Display results (charts + details)
        showAnalysisResults(analysis);
        updateStatus('Video analysis complete', 'success');

        // Cleanup
        try { URL.revokeObjectURL(url); } catch (e) { }
        off.remove();

      } catch (error) {
        console.error('Video analysis failed:', error);
        updateStatus(`Video analysis failed: ${error.message}`, 'error');
      }
    }

    // Clear all content
    function clearAll() {
      // Hide all containers
      if (recordedVideoContainer) recordedVideoContainer.style.display = 'none';
      if (capturedImageContainer) capturedImageContainer.style.display = 'none';
      if (analysisResults) analysisResults.style.display = 'none';
      if (result) result.style.display = 'none';

      // Clear video
      if (recordedVideo) {
        recordedVideo.src = '';
        URL.revokeObjectURL(recordedVideo.src);
      }

      // Clear image
      if (capturedImage) {
        capturedImage.src = '';
      }

      // Destroy charts
      if (window.analysisPieChart) {
        window.analysisPieChart.destroy();
        window.analysisPieChart = null;
      }
      if (window.analysisBarChart) {
        window.analysisBarChart.destroy();
        window.analysisBarChart = null;
      }

      updateStatus('All content cleared', 'info');
    }

    // Event listeners
    function initEventListeners() {
      // Capture button
      if (snap) {
        snap.addEventListener('click', captureAndSave);
      }

      // Recording buttons
      if (startRecordBtn) {
        startRecordBtn.addEventListener('click', function (e) {
          e.preventDefault();
          // If webcam not ready, attempt to initialize and inform the user
          if (!isWebcamReady || !currentStream) {
            updateStatus('Webcam not ready — attempting to start webcam...', 'info');
            initWebcam();
            return;
          }
          // Start recording
          startRecording();
        });
      }

      if (stopRecordBtn) {
        stopRecordBtn.addEventListener('click', stopRecording);
      }

      // Download buttons
      if (downloadVideoBtn) {
        downloadVideoBtn.addEventListener('click', downloadVideo);
      }

      if (downloadImageBtn) {
        downloadImageBtn.addEventListener('click', downloadImage);
      }

      // Analyze buttons
      if (analyzeVideoBtn) {
        analyzeVideoBtn.addEventListener('click', async () => {
          try {
            if (lastRecordedBlob) {
              analyzeVideo(lastRecordedBlob);
              return;
            }

            if (recordedVideo && recordedVideo.src) {
              // Try to fetch the blob from the video src (works for object URLs and hosted files)
              try {
                updateStatus('Preparing video for analysis...', 'info');
                const resp = await fetch(recordedVideo.src);
                if (!resp.ok) throw new Error(`Failed to fetch video: ${resp.status}`);
                const blob = await resp.blob();
                // store for later
                lastRecordedBlob = blob;
                analyzeVideo(blob);
                return;
              } catch (err) {
                console.warn('Fetching recorded video blob failed:', err);
                updateStatus('Unable to read recorded video; please re-record and try again.', 'error');
                return;
              }
            }

            updateStatus('No recorded video to analyze', 'error');
          } catch (err) {
            console.error('Analyze button handler failed:', err);
            updateStatus('Analyze failed', 'error');
          }
        });
      }

      if (analyzeImageBtn) {
        analyzeImageBtn.addEventListener('click', () => {
          if (capturedImage && capturedImage.src) {
            // Re-analyze the captured image
            updateStatus('Re-analyzing image...', 'info');
            // TODO: Implement re-analysis
          }
        });
      }

      // Clear all button
      if (clearAllBtn) {
        clearAllBtn.addEventListener('click', clearAll);
      }

      // Retry button
      if (retryButton) {
        retryButton.addEventListener('click', () => {
          updateStatus('Retrying webcam access...', 'info');
          showRetryButton(false);
          initWebcam();
        });
      }

      // Quality change
      if (qualitySelect) {
        qualitySelect.addEventListener('change', () => {
          if (isWebcamReady) {
            updateStatus('Quality setting changed. Restart webcam to apply.', 'info');
          }
        });
      }

      // Max time change
      if (maxTimeSelect) {
        maxTimeSelect.addEventListener('change', () => {
          maxRecordingTime = parseInt(maxTimeSelect.value);
        });
      }
    }

    // Get available cameras
    async function getAvailableCameras() {
      try {
        const devices = await navigator.mediaDevices.enumerateDevices();
        const videoDevices = devices.filter(device => device.kind === 'videoinput');
        console.log('Available cameras:', videoDevices);
        return videoDevices;
      } catch (error) {
        console.error('Error getting cameras:', error);
        return [];
      }
    }

    // Initialize everything
    async function init() {
      console.log('Initializing video recording application...');

      // Get available cameras first
      const cameras = await getAvailableCameras();
      if (cameras.length === 0) {
        updateStatus('No cameras found on this device', 'error');
        return;
      }

      console.log(`Found ${cameras.length} camera(s)`);
      initEventListeners();
      initWebcam();
    }

    // Cleanup function
    function cleanup() {
      if (currentStream) {
        currentStream.getTracks().forEach(track => {
          track.stop();
          console.log('Stopped track:', track.kind);
        });
        currentStream = null;
      }

      if (recordingTimerInterval) {
        clearInterval(recordingTimerInterval);
        recordingTimerInterval = null;
      }

      if (mediaRecorder && mediaRecorder.state === 'recording') {
        mediaRecorder.stop();
      }
    }

    // Cleanup on page unload
    window.addEventListener('beforeunload', cleanup);
    window.addEventListener('unload', cleanup);

    // Start the application
    init();

  }); // End of DOMContentLoaded

})();
