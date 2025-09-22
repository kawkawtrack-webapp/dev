(function(){
  // Wait for DOM to be ready
  document.addEventListener('DOMContentLoaded', function() {
    console.log('Webcam module initializing...');
    
    // Get DOM elements
  const video = document.getElementById('video');
  const canvas = document.getElementById('canvas');
  const snap = document.getElementById('snap');
  const result = document.getElementById('result');
  const preview = document.getElementById('preview');
  const uploadForm = document.getElementById('uploadForm');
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
    
    // Check if required elements exist
    if (!video || !canvas || !snap) {
      console.error('Required webcam elements not found');
      return;
    }

    // Global variables
    let currentStream = null;
    let isWebcamReady = false;

    // Utility functions
  function getCSRF(){
    const el = document.querySelector('[name=csrfmiddlewaretoken]');
    return el ? el.value : '';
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

    // Webcam initialization
    async function initWebcam() {
      try {
        updateStatus('Initializing HD webcam...', 'info');
        
        // Check browser support
        if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
          throw new Error('getUserMedia is not supported in this browser');
        }
        
        // Check HTTPS requirement
        if (location.protocol !== 'https:' && location.hostname !== 'localhost' && location.hostname !== '127.0.0.1') {
          throw new Error('Webcam requires HTTPS or localhost');
        }
        
        console.log('Requesting HD webcam access...');
        
        // Stop any existing stream
        if (currentStream) {
          currentStream.getTracks().forEach(track => track.stop());
        }
        
        // Try HD settings first, fallback to basic if needed
        let stream;
        try {
          // Try HD settings first
          stream = await navigator.mediaDevices.getUserMedia({
            video: {
              width: { ideal: 1920, min: 1280 },
              height: { ideal: 1080, min: 720 },
              facingMode: 'user',
              frameRate: { ideal: 30, max: 60 }
            },
            audio: false
          });
          console.log('HD webcam access granted');
        } catch (hdError) {
          console.log('HD settings failed, trying standard settings...');
          // Fallback to standard settings
          stream = await navigator.mediaDevices.getUserMedia({
            video: {
              width: { ideal: 1280, min: 640 },
              height: { ideal: 720, min: 480 },
              facingMode: 'user',
              frameRate: { ideal: 30, max: 60 }
            },
            audio: false
          });
          console.log('Standard webcam access granted');
        }
        
        currentStream = stream;
        
        // Set video properties before assigning stream
        video.style.display = 'block';
        video.style.backgroundColor = '#000';
      video.srcObject = stream;
        
        // Wait for video to be ready with multiple event listeners
        const handleVideoReady = () => {
          console.log('Video ready, dimensions:', video.videoWidth, 'x', video.videoHeight);
          video.play().then(() => {
            isWebcamReady = true;
            updateStatus('HD Webcam ready - Click capture to take photo', 'success');
            showRetryButton(false);
            snap.style.display = 'block';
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
      }
    }

    // Capture and save image (robust)
    async function captureAndSave() {
      try {
        // If webcam isn't marked ready, try to initialize again
        if (!isWebcamReady || !currentStream) {
          updateStatus('Webcam not ready, attempting to initialize...', 'info');
          await initWebcam();
        }

        if (!isWebcamReady || !currentStream) {
          throw new Error('Webcam not ready');
        }

        // Disable capture button
        if (snap) {
          snap.disabled = true;
          snap.textContent = 'Capturing...';
        }

        // Ensure canvas context is available and sized to video
        const ctx = canvas.getContext && canvas.getContext('2d');
        if (!ctx) throw new Error('Unable to get canvas 2D context');

        const w = video.videoWidth || canvas.width || 320;
        const h = video.videoHeight || canvas.height || 240;
        canvas.width = w;
        canvas.height = h;

        ctx.drawImage(video, 0, 0, w, h);

        // Convert to blob for upload
        const dataUrl = canvas.toDataURL('image/jpeg', 0.9);

        console.log('Image captured, sending to server...');
        updateStatus('Processing captured image...', 'info');

        // Send to server for analysis and saving
        const response = await sendImageToServer(dataUrl);

        if (response && response.success) {
          console.log('Image saved and analyzed successfully');
          updateStatus('Photo captured and saved!', 'success');

          // Display the captured image
          displayCapturedImage(response.image_url, response.analysis);

          // Show analysis results
          showAnalysisResults(response.analysis);

        } else {
          throw new Error((response && response.error) ? response.error : 'Failed to save image');
        }

      } catch (error) {
        console.error('Capture failed:', error);
        if (typeof updateStatus === 'function') updateStatus(`Capture failed: ${error.message}`, 'error');
        if (result) {
          result.style.display = 'block';
          result.className = 'mt-3 alert alert-danger';
          result.innerText = `Capture failed: ${error.message}`;
        }
      } finally {
        // Re-enable capture button
        if (snap) {
          snap.disabled = false;
          snap.textContent = 'Capture & Analyze';
        }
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
      // Create or update captured image display
      let capturedImageContainer = document.getElementById('capturedImageContainer');
      if (!capturedImageContainer) {
        capturedImageContainer = document.createElement('div');
        capturedImageContainer.id = 'capturedImageContainer';
        capturedImageContainer.className = 'mt-3';
        
        // Insert after the webcam section
        const webcamSection = document.querySelector('.d-flex.flex-column.align-items-start');
        webcamSection.parentNode.insertBefore(capturedImageContainer, webcamSection.nextSibling);
      }
      
      capturedImageContainer.innerHTML = `
        <div class="card">
          <div class="card-header">
            <h6 class="mb-0">📸 Captured Photo</h6>
          </div>
          <div class="card-body text-center">
            <img src="${imageUrl}" alt="Captured photo" class="img-fluid rounded" style="max-width: 100%; max-height: 300px;">
            <div class="mt-2">
              <small class="text-muted">Saved to: ${imageUrl}</small>
            </div>
          </div>
        </div>
      `;
    }

    // Show analysis results
    function showAnalysisResults(analysis) {
      result.style.display = 'block';
      result.className = 'mt-3 alert alert-success';
      result.innerHTML = `
        <strong>Analysis Complete!</strong><br>
        <strong>Dominant Emotion:</strong> ${analysis.dominant_emotion}<br>
        <strong>Confidence:</strong> ${analysis.score}%<br>
        <small class="text-muted">Image saved and analyzed successfully</small>
      `;
      
      // Show inline pie chart if raw data available
      if (analysis.raw) {
        renderInlinePieChart(analysis.raw);
      }
    }

    // Render inline pie chart
    function renderInlinePieChart(raw) {
      try {
        const chartWrapper = document.getElementById('inlineChartWrapper');
        if (!chartWrapper) return;
        
        chartWrapper.style.display = 'block';
        const ctx = document.getElementById('inlinePieChart').getContext('2d');
        
        // Destroy existing chart
        if (window.inlinePieChart) {
          window.inlinePieChart.destroy();
        }
        
        const EMOTIONS = ['happy', 'sad', 'neutral', 'angry', 'surprise', 'fear', 'disgust'];
        const labels = EMOTIONS.map(l => l.charAt(0).toUpperCase() + l.slice(1));
        const values = EMOTIONS.map(k => parseFloat((raw && raw[k]) ? raw[k] : 0));
        const colors = ['#198754', '#6c757d', '#0d6efd', '#dc3545', '#fd7e14', '#6f42c1', '#20c997'];
        
        window.inlinePieChart = new Chart(ctx, {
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
                  usePointStyle: true
                }
              },
              tooltip: {
                callbacks: {
                  label: function(context) {
                    return context.label + ': ' + context.parsed + '%';
                  }
                }
              }
            },
            animation: {
              animateRotate: true,
              animateScale: true,
              duration: 1000
            }
          }
        });
        // Populate inline emotion list if present
        try {
          populateInlineEmotionList(raw);
        } catch (err) {
          // ignore
        }
      } catch (error) {
        console.error('Failed to render pie chart:', error);
      }
    }

    function populateInlineEmotionList(raw) {
      const list = document.getElementById('inlineEmotionList');
      if (!list) return;
      list.innerHTML = '';
      const EMOTIONS = ['happy', 'sad', 'neutral', 'angry', 'surprise', 'fear', 'disgust'];
      EMOTIONS.forEach(k => {
        const v = parseFloat((raw && raw[k]) ? raw[k] : 0).toFixed(1);
        const item = document.createElement('div');
        item.className = 'd-flex justify-content-between small align-items-center list-group-item';
        item.innerHTML = `<div>${k.charAt(0).toUpperCase()+k.slice(1)}</div><div>${v}%</div>`;
        list.appendChild(item);
      });
    }

    // Show pie chart modal
    function showPieChartModal(raw, imageUrl = '') {
      try {
        const EMOTIONS = ['happy', 'sad', 'neutral', 'angry', 'surprise', 'fear', 'disgust'];
        const labels = EMOTIONS.map(l => l.charAt(0).toUpperCase() + l.slice(1));
        const values = EMOTIONS.map(k => parseFloat((raw && raw[k]) ? raw[k] : 0));
        const colors = ['#198754', '#6c757d', '#0d6efd', '#dc3545', '#fd7e14', '#6f42c1', '#20c997'];
        
        // Render pie chart in modal
        const ctx = document.getElementById('modalPieChart').getContext('2d');
        if (window.modalPieChart) window.modalPieChart.destroy();
        
        window.modalPieChart = new Chart(ctx, {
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
                  padding: 20,
                  usePointStyle: true,
                  font: { size: 12 }
                }
              },
              tooltip: {
                callbacks: {
                  label: function(context) {
                    return context.label + ': ' + context.parsed + '%';
                  }
                }
              }
            },
            animation: {
              animateRotate: true,
              animateScale: true,
              duration: 1000
            }
          }
        });
        
        // Show image if available
        const imageWrapper = document.getElementById('pieChartImageWrapper');
        if (imageUrl && imageWrapper) {
          imageWrapper.innerHTML = `
            <img src="${imageUrl}" alt="Analysis image" class="img-fluid rounded" style="max-width: 200px;">
          `;
        } else if (imageWrapper) {
          imageWrapper.innerHTML = '';
        }
        
        // Show modal
        const modal = new bootstrap.Modal(document.getElementById('pieChartModal'));
        modal.show();
        
      } catch (error) {
        console.error('Failed to show pie chart modal:', error);
      }
    }

    // Show bar chart modal
    function showBarChartModal(raw, imageUrl = '') {
      try {
        const EMOTIONS = ['happy', 'sad', 'neutral', 'angry', 'surprise', 'fear', 'disgust'];
        const labels = EMOTIONS.map(l => l.charAt(0).toUpperCase() + l.slice(1));
        const values = EMOTIONS.map(k => parseFloat((raw && raw[k]) ? raw[k] : 0));
        const colors = ['#198754', '#6c757d', '#0d6efd', '#dc3545', '#fd7e14', '#6f42c1', '#20c997'];
        
        // Render bar chart in modal
        const ctx = document.getElementById('barChart').getContext('2d');
        if (window.barChart) window.barChart.destroy();
        
        window.barChart = new Chart(ctx, {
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
                  label: function(context) {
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
                  callback: function(value) {
                    return value + '%';
                  }
                }
              }
            },
            animation: {
              duration: 1000
            }
          }
        });
        
        // Show image if available
        const imageWrapper = document.getElementById('barChartImageWrapper');
        if (imageUrl && imageWrapper) {
          imageWrapper.innerHTML = `
            <img src="${imageUrl}" alt="Analysis image" class="img-fluid rounded" style="max-width: 200px;">
          `;
        } else if (imageWrapper) {
          imageWrapper.innerHTML = '';
        }
        
        // Show modal
        const modal = new bootstrap.Modal(document.getElementById('barChartModal'));
        modal.show();
        
      } catch (error) {
        console.error('Failed to show bar chart modal:', error);
      }
    }

    // Show details modal with both charts
    function showModalWithData(raw, imageUrl = '') {
      try {
        const EMOTIONS = ['happy', 'sad', 'neutral', 'angry', 'surprise', 'fear', 'disgust'];
        const labels = EMOTIONS.map(l => l.charAt(0).toUpperCase() + l.slice(1));
        const values = EMOTIONS.map(k => parseFloat((raw && raw[k]) ? raw[k] : 0));
        const colors = ['#198754', '#6c757d', '#0d6efd', '#dc3545', '#fd7e14', '#6f42c1', '#20c997'];
        
        // Render pie chart
        const pieCtx = document.getElementById('detailsChart').getContext('2d');
        if (window.detailsChart) window.detailsChart.destroy();
        window.detailsChart = new Chart(pieCtx, {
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
                  label: function(context) {
                    return context.label + ': ' + context.parsed + '%';
                  }
                }
              }
            }
          }
        });
        
        // Render bar chart
        const barCtx = document.getElementById('detailsBarChart').getContext('2d');
        if (window.detailsBarChart) window.detailsBarChart.destroy();
        window.detailsBarChart = new Chart(barCtx, {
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
                  label: function(context) {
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
                  callback: function(value) {
                    return value + '%';
                  }
                }
              }
            }
          }
        });
        
        // Show image if available
        const imageWrapper = document.getElementById('detailsImageWrapper');
        if (imageUrl && imageWrapper) {
          imageWrapper.innerHTML = `
            <img src="${imageUrl}" alt="Analysis image" class="img-fluid rounded" style="max-width: 300px;">
          `;
        } else if (imageWrapper) {
          imageWrapper.innerHTML = '';
        }
        
        // Show modal
        const modal = new bootstrap.Modal(document.getElementById('detailsModal'));
        modal.show();
        
      } catch (error) {
        console.error('Failed to show details modal:', error);
      }
    }

    // File upload handling
    function initFileUpload() {
      if (!uploadForm) return;
      
      // File preview
      uploadForm.addEventListener('change', (ev) => {
    const fileInput = uploadForm.querySelector('input[type=file]');
        if (fileInput && fileInput.files && fileInput.files[0]) {
      const reader = new FileReader();
          reader.onload = function(e) {
        preview.src = e.target.result;
        preview.style.display = 'block';
      };
      reader.readAsDataURL(fileInput.files[0]);
    }
  });

      // File upload submit
      uploadForm.addEventListener('submit', async (ev) => {
    ev.preventDefault();
        
    const formData = new FormData(uploadForm);
        formData.append('source', 'upload');
        
    result.style.display = 'block';
    result.className = 'mt-3 alert alert-info';
        result.innerText = 'Analyzing uploaded image...';
        
        try {
          const resp = await fetch('/analyze/', {
            method: 'POST',
            body: formData,
            headers: {
              'X-CSRFToken': getCSRF()
            }
          });

          if (!resp.ok) {
            const text = await resp.text().catch(() => '');
            throw new Error(`Upload failed: ${resp.status} ${resp.statusText} ${text}`);
          }

          const json = await resp.json();

          // Backend returns an object like { success: true, image_url: '...', analysis: {...} }
          if (json && json.success) {
            const analysis = json.analysis || {};
            showAnalysisResults(analysis);

            // Display uploaded image
            if (json.image_url) {
              displayCapturedImage(json.image_url, analysis);
            }
          } else {
            throw new Error((json && json.error) ? json.error : 'Analysis failed');
          }

        } catch (error) {
          console.error('Upload failed:', error);
          result.className = 'mt-3 alert alert-danger';
          result.innerText = `Upload failed: ${error.message}`;
        }
      });
    }

    // Event listeners
    function initEventListeners() {
      // Capture button
      if (snap) {
        snap.addEventListener('click', captureAndSave);
      }
      
      // Retry button
      if (retryButton) {
        retryButton.addEventListener('click', () => {
          updateStatus('Retrying webcam access...', 'info');
          showRetryButton(false);
          initWebcam();
        });
      }
      
      // Chart button event listeners (using event delegation)
      document.addEventListener('click', (e) => {
        if (e.target.classList.contains('show-pie')) {
          e.preventDefault();
          const raw = e.target.getAttribute('data-raw');
          const image = e.target.getAttribute('data-image');
          try {
            const rawData = JSON.parse(raw);
            // If an inline chart area exists (index page), render inline instead of modal
            const inlineWrapper = document.getElementById('inlineChartWrapper');
            if (inlineWrapper) {
              // Render the inline pie chart
              try {
                renderInlinePieChart(rawData);
                // If an image URL is provided, show it in the captured image container
                if (image) {
                  // reuse displayCapturedImage helper to show the thumbnail
                  displayCapturedImage(decodeURIComponent(image), { raw: rawData, dominant_emotion: '' });
                }
              } catch (err) {
                console.error('Failed to render inline pie chart:', err);
                // fallback to modal
                showPieChartModal(rawData, image);
              }
            } else {
              // No inline area -> show modal as before
              showPieChartModal(rawData, image);
            }
          } catch (error) {
            console.error('Error parsing pie chart data:', error);
          }
        }
        
        if (e.target.classList.contains('show-bar')) {
          e.preventDefault();
          const raw = e.target.getAttribute('data-raw');
          const image = e.target.getAttribute('data-image');
          try {
            const rawData = JSON.parse(raw);
            showBarChartModal(rawData, image);
          } catch (error) {
            console.error('Error parsing bar chart data:', error);
          }
        }
        
        if (e.target.classList.contains('view-details')) {
          e.preventDefault();
          const raw = e.target.getAttribute('data-raw');
          const image = e.target.getAttribute('data-image');
          try {
            const rawData = JSON.parse(raw);
            showModalWithData(rawData, image);
          } catch (error) {
            console.error('Error parsing details data:', error);
          }
        }
      });
      
      // Initialize file upload
      initFileUpload();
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
      console.log('Initializing webcam application...');
      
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
    }

    // Cleanup on page unload
    window.addEventListener('beforeunload', cleanup);
    window.addEventListener('unload', cleanup);

    // Start the application
    init();

  }); // End of DOMContentLoaded

})();
