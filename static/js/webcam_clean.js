(function(){
  // Wait for DOM to be ready
  document.addEventListener('DOMContentLoaded', function() {
    const video = document.getElementById('video');
    const canvas = document.getElementById('canvas');
    const snap = document.getElementById('snap');
    const result = document.getElementById('result');
    const preview = document.getElementById('preview');
    const uploadForm = document.getElementById('uploadForm');
    
    // Check if elements exist
    if (!video || !canvas || !snap) {
      console.error('Required webcam elements not found');
      return;
    }

    function getCSRF(){
      const el = document.querySelector('[name=csrfmiddlewaretoken]');
      return el ? el.value : '';
    }

    async function init(){
      try{
        // Check if getUserMedia is supported
        if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
          throw new Error('getUserMedia is not supported in this browser');
        }
        
        // Check if we're on HTTPS or localhost
        if (location.protocol !== 'https:' && location.hostname !== 'localhost' && location.hostname !== '127.0.0.1') {
          throw new Error('Webcam requires HTTPS or localhost');
        }
        
        console.log('Requesting webcam access...');
        const stream = await navigator.mediaDevices.getUserMedia({
          video: {
            width: { ideal: 640 },
            height: { ideal: 480 },
            facingMode: 'user'
          }
        });
        
        console.log('Webcam access granted');
        video.srcObject = stream;
        
        // Show success message
        const webcamStatus = document.getElementById('webcamStatus');
        if (webcamStatus) {
          webcamStatus.innerHTML = '<small class="text-success">✓ Webcam ready</small>';
        }
        
      }catch(e){
        console.error('Webcam error:', e);
        
        // Show error message
        const webcamStatus = document.getElementById('webcamStatus');
        const retryButton = document.getElementById('retryWebcam');
        if (webcamStatus) {
          let errorMsg = 'Webcam not available';
          if (e.name === 'NotAllowedError') {
            errorMsg = 'Camera permission denied. Please allow camera access.';
          } else if (e.name === 'NotFoundError') {
            errorMsg = 'No camera found on this device.';
          } else if (e.name === 'NotSupportedError') {
            errorMsg = 'Camera not supported in this browser.';
          } else if (e.message.includes('HTTPS')) {
            errorMsg = 'Camera requires HTTPS or localhost.';
          }
          webcamStatus.innerHTML = `<small class="text-danger">⚠ ${errorMsg}</small>`;
          
          // Show retry button
          if (retryButton) {
            retryButton.style.display = 'inline-block';
          }
        }
        
        // Hide webcam elements
        if(video) video.style.display = 'none';
        if(snap) snap.style.display = 'none';
      }
    }
    
    // Initialize webcam
    init();
    
    // Retry webcam button
    const retryButton = document.getElementById('retryWebcam');
    if (retryButton) {
      retryButton.addEventListener('click', () => {
        const webcamStatus = document.getElementById('webcamStatus');
        if (webcamStatus) {
          webcamStatus.innerHTML = '<small class="text-muted">Retrying webcam access...</small>';
        }
        retryButton.style.display = 'none';
        init();
      });
    }

    // Webcam capture
    if(snap){
      snap.addEventListener('click', async ()=>{
        try {
          // Check if video is ready
          if (!video.srcObject || video.readyState < 2) {
            throw new Error('Video not ready. Please wait for webcam to initialize.');
          }
          
          // Disable button during capture
          snap.disabled = true;
          snap.textContent = 'Capturing...';
          
          const ctx = canvas.getContext('2d');
          ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
          const dataUrl = canvas.toDataURL('image/jpeg', 0.8);
          
          console.log('Image captured, sending for analysis...');
          await sendImageData(dataUrl);
          
        } catch (error) {
          console.error('Capture error:', error);
          result.style.display = 'block';
          result.className = 'mt-3 alert alert-danger';
          result.innerText = `Capture failed: ${error.message}`;
        } finally {
          // Re-enable button
          snap.disabled = false;
          snap.textContent = 'Capture & Analyze';
        }
      });
    }

    // File upload preview + AJAX submit
    uploadForm.addEventListener('change', (ev)=>{
      const fileInput = uploadForm.querySelector('input[type=file]');
      if(fileInput && fileInput.files && fileInput.files[0]){
        const reader = new FileReader();
        reader.onload = function(e){
          preview.src = e.target.result;
          preview.style.display = 'block';
        };
        reader.readAsDataURL(fileInput.files[0]);
      }
    });

    uploadForm.addEventListener('submit', async (ev)=>{
      ev.preventDefault();
      const formData = new FormData(uploadForm);
      const csrftoken = getCSRF();
      result.style.display = 'block';
      result.className = 'mt-3 alert alert-info';
      result.innerText = 'Analyzing upload...';
      const resp = await fetch('/analyze/', {method:'POST', body: formData, headers: {'X-CSRFToken': csrftoken}});
      if(!resp.ok){
        result.className = 'mt-3 alert alert-danger';
        result.innerText = `Error: ${resp.status} ${resp.statusText}`;
        return;
      }
      const json = await resp.json();
      showResult(json);
      // prepend new record to list (include raw scores and image_url if present)
      prependRecord(json.dominant_emotion, json.score, json.raw, json.image_url, json.record_id);
    });

    async function sendImageData(dataUrl){
      result.style.display = 'block';
      result.className = 'mt-3 alert alert-info';
      result.innerText = 'Analyzing capture...';
      const form = new FormData();
      form.append('image_data', dataUrl);
      const csrftoken = getCSRF();
      const resp = await fetch('/analyze/', {method:'POST', body: form, headers: {'X-CSRFToken': csrftoken}});
      if(!resp.ok){
        result.className = 'mt-3 alert alert-danger';
        result.innerText = `Error: ${resp.status} ${resp.statusText}`;
        return;
      }
      const json = await resp.json();
      showResult(json);
      prependRecord(json.dominant_emotion, json.score, json.raw, json.image_url, json.record_id);
    }

    function showResult(json){
      result.className = 'mt-3 alert alert-success';
      result.innerText = `Emotion: ${json.dominant_emotion} (score: ${json.score})`;
      // render inline pie chart when raw scores are available
      if(json.raw){
        renderInlinePie(json.raw);
        // also open modal showing this result's pie + image every time
        showModalWithData(json.raw, json.image_url || json.image || '');
      } else {
        // hide inline chart if no data
        const wrap = document.getElementById('inlineChartWrapper');
        if(wrap) wrap.style.display = 'none';
      }
    }

    function showModalWithData(raw, image_url){
      try{
        const EMOTIONS = ['happy','sad','neutral','angry','surprise','fear','disgust'];
        const labels = EMOTIONS.map(l=>l.charAt(0).toUpperCase()+l.slice(1));
        const values = EMOTIONS.map(k=>parseFloat((raw && raw[k]) ? raw[k] : 0));
        const colors = [ '#198754','#6c757d','#0d6efd','#dc3545','#fd7e14','#6f42c1','#20c997' ];
        
        // Render pie chart
        const pieCtx = document.getElementById('detailsChart').getContext('2d');
        if(window.detailsChart) window.detailsChart.destroy();
        window.detailsChart = new Chart(pieCtx, {
          type: 'pie',
          data: { labels: labels, datasets: [{ data: values, backgroundColor: colors.slice(0, labels.length) }] },
          options: { responsive: true }
        });
        
        // Render bar chart
        const barCtx = document.getElementById('detailsBarChart').getContext('2d');
        if(window.detailsBarChart) window.detailsBarChart.destroy();
        window.detailsBarChart = new Chart(barCtx, {
          type: 'bar',
          data: { 
            labels: labels, 
            datasets: [{ 
              label: 'Emotion Score (%)', 
              data: values, 
              backgroundColor: colors.slice(0, labels.length),
              borderColor: colors.slice(0, labels.length),
              borderWidth: 1
            }] 
          },
          options: { 
            responsive: true,
            animation: { duration: 700, easing: 'easeOutQuart' },
            plugins: { 
              tooltip: { enabled: true, mode: 'index' }, 
              legend: { display: false } 
            },
            scales: { 
              y: { 
                beginAtZero: true, 
                max: 100, 
                ticks: { stepSize: 10 } 
              } 
            }
          }
        });
        
        const imgWrap = document.getElementById('detailsImageWrapper');
        let imgUrl = image_url || '';
        try{ imgUrl = decodeURIComponent(imgUrl); }catch(e){}
        if(imgWrap){
          if(imgUrl){
            imgWrap.innerHTML = `<img src="${imgUrl}" alt="record image" style="max-width:100%; height:auto; border-radius:6px;" />`;
          } else {
            imgWrap.innerHTML = '';
          }
        }
        const modalEl = document.getElementById('detailsModal');
        const modal = new bootstrap.Modal(modalEl);
        modal.show();
      }catch(e){
        console.warn('showModalWithData failed', e);
      }
    }

    function renderInlinePie(raw){
      try{
        const wrap = document.getElementById('inlineChartWrapper');
        if(wrap) wrap.style.display = 'block';
        const ctx = document.getElementById('inlinePieChart').getContext('2d');
        // Ensure full ordered emotion set
        const EMOTIONS = ['happy','sad','neutral','angry','surprise','fear','disgust'];
        const labels = EMOTIONS.map(l=>l.charAt(0).toUpperCase()+l.slice(1));
        const values = EMOTIONS.map(k=>parseFloat((raw && raw[k]) ? raw[k] : 0));
        const colors = [ '#198754','#6c757d','#0d6efd','#dc3545','#fd7e14','#6f42c1','#20c997' ];
        if(window.inlinePie) window.inlinePie.destroy();
        window.inlinePie = new Chart(ctx, {
          type: 'pie',
          data: { labels: labels, datasets: [{ data: values, backgroundColor: colors.slice(0, labels.length) }] },
          options: { responsive: true, plugins: { legend: { position: 'bottom' } } }
        });
      }catch(e){
        console.warn('inline pie render failed', e);
      }
    }

    function buildBars(raw){
      const EMOTIONS = ['happy','sad','neutral','angry','surprise','fear','disgust'];
      let html = '';
      EMOTIONS.forEach(k=>{
        const v = raw && raw[k] ? raw[k] : 0;
        const cls = 'emotion-' + k.toLowerCase();
        html += `<div class="d-flex justify-content-between small"><div>${k.charAt(0).toUpperCase()+k.slice(1)}</div><div>${v}%</div></div>`;
        html += `<div class="progress mb-2" style="height:8px"><div class="progress-bar ${cls}" role="progressbar" style="width: ${v}%;" aria-valuenow="${v}" aria-valuemin="0" aria-valuemax="100"></div></div>`;
      });
      return html;
    }

    function prependRecord(emotion, score, raw, image_url, record_id){
      const list = document.getElementById('records');
      if(!list) return;
      const li = document.createElement('li');
      li.className = 'list-group-item';
      let rawAttr = raw ? JSON.stringify(raw) : '{}';
      // escape single quotes to avoid breaking attributes
      rawAttr = rawAttr.replace(/'/g, '&#39;');
      // include a data-emotion attribute for filtering and data-image
      li.setAttribute('data-dominant', emotion || '');
      li.setAttribute('data-image', image_url || '');
      const recordIdParam = record_id ? `?record_id=${record_id}` : '';
      let inner = `<div class="d-flex justify-content-between align-items-start"><div><strong>${emotion}</strong> — ${new Date().toLocaleString()}`;
      if(raw){
        inner += `<div class="mt-2">${buildBars(raw)}</div>`;
      }
      inner += `</div><div class="ms-3 d-flex flex-column"><div class="mb-1"><a href="/pie-chart/${recordIdParam}" class="btn btn-sm btn-outline-primary" aria-label="View details">View</a><button class="btn btn-sm btn-outline-success show-pie ms-1" data-raw='${rawAttr}' data-image='${encodeURIComponent(image_url || '')}' aria-label="Show pie chart">📊</button><button class="btn btn-sm btn-outline-info show-bar ms-1" data-raw='${rawAttr}' data-image='${encodeURIComponent(image_url || '')}' aria-label="Show bar chart">📈</button></div></div>`;
      li.innerHTML = inner;
      list.insertBefore(li, list.firstChild);
    }

    // Search functionality
    function initializeSearch(){
      const searchForm = document.getElementById('searchForm');
      const searchInput = document.getElementById('searchInput');
      
      if(searchForm && searchInput){
        searchForm.addEventListener('submit', (e) => {
          e.preventDefault();
          performSearch(searchInput.value.trim());
        });
        
        // Also search on input change with debouncing
        let searchTimeout;
        searchInput.addEventListener('input', (e) => {
          clearTimeout(searchTimeout);
          searchTimeout = setTimeout(() => {
            performSearch(e.target.value.trim());
          }, 300);
        });
      }
    }

    function performSearch(query){
      const recordsList = document.getElementById('records');
      if(!recordsList) return;
      
      const records = Array.from(recordsList.children);
      
      if(!query){
        // Show all records if no search query
        records.forEach(record => {
          record.style.display = '';
        });
        return;
      }
      
      const searchTerm = query.toLowerCase();
      
      records.forEach(record => {
        const emotion = (record.getAttribute('data-dominant') || '').toLowerCase();
        const timestamp = record.textContent.toLowerCase();
        
        // Search in emotion type and timestamp
        const matches = emotion.includes(searchTerm) || timestamp.includes(searchTerm);
        
        record.style.display = matches ? '' : 'none';
      });
    }

    // Initialize search functionality
    initializeSearch();
    
    // Use event delegation on the records list so both server-rendered and dynamic items work
    const recordsList = document.getElementById('records');
    if(recordsList){
      recordsList.addEventListener('click', (ev)=>{
        const btn = ev.target.closest('.show-bar, .filter-emotion');
        if(!btn) return;
        // filter button: toggle filter AND show this record's pie in modal
        if(btn.classList.contains('filter-emotion')){
          const emotion = btn.getAttribute('data-emotion');
          toggleFilter(emotion);
          // try to find this record's raw data (from sibling view/show buttons)
          const li = btn.closest('li');
          let rawAttr = '';
          if(li){
            const source = li.querySelector('[data-raw]');
            if(source) rawAttr = source.getAttribute('data-raw') || '';
          }
          let raw = {};
          try{ raw = JSON.parse((rawAttr||'{}').replace(/&#39;/g, "'")); }catch(e){ raw = {}; }
          // redirect to pie chart page
          window.location.href = '/pie-chart/';
          return;
        }
        // bar chart button - shows only bar chart
        if(btn.classList.contains('show-bar')){
          const rawAttr = btn.getAttribute('data-raw') || '{}';
          let raw = {};
          try{ raw = JSON.parse(rawAttr.replace(/&#39;/g, "'")); }catch(e){ raw = {}; }
          showBarChartModal(raw, btn.getAttribute('data-image') || btn.closest('li')?.getAttribute('data-image') || '');
          return;
        }
        // pie chart and view buttons are now links, so they will navigate to /pie-chart/ page
      });
    }

    function showBarChartModal(raw, image_url){
      try{
        const EMOTIONS = ['happy','sad','neutral','angry','surprise','fear','disgust'];
        const labels = EMOTIONS.map(l=>l.charAt(0).toUpperCase()+l.slice(1));
        const values = EMOTIONS.map(k=>parseFloat((raw && raw[k]) ? raw[k] : 0));
        const colors = [ '#198754','#6c757d','#0d6efd','#dc3545','#fd7e14','#6f42c1','#20c997' ];
        
        // Render bar chart
        const barCtx = document.getElementById('barChart').getContext('2d');
        if(window.barChart) window.barChart.destroy();
        window.barChart = new Chart(barCtx, {
          type: 'bar',
          data: { 
            labels: labels, 
            datasets: [{ 
              label: 'Emotion Score (%)', 
              data: values, 
              backgroundColor: colors.slice(0, labels.length),
              borderColor: colors.slice(0, labels.length),
              borderWidth: 1
            }] 
          },
          options: { 
            responsive: true,
            animation: { duration: 700, easing: 'easeOutQuart' },
            plugins: { 
              tooltip: { enabled: true, mode: 'index' }, 
              legend: { display: false } 
            },
            scales: { 
              y: { 
                beginAtZero: true, 
                max: 100, 
                ticks: { stepSize: 10 } 
              } 
            }
          }
        });
        
        const imgWrap = document.getElementById('barChartImageWrapper');
        let imgUrl = image_url || '';
        try{ imgUrl = decodeURIComponent(imgUrl); }catch(e){}
        if(imgWrap){
          if(imgUrl){
            imgWrap.innerHTML = `<img src="${imgUrl}" alt="record image" style="max-width:100%; height:auto; border-radius:6px;" />`;
          } else {
            imgWrap.innerHTML = '';
          }
        }
        const modalEl = document.getElementById('barChartModal');
        const modal = new bootstrap.Modal(modalEl);
        modal.show();
      }catch(e){
        console.warn('showBarChartModal failed', e);
      }
    }

    let activeFilter = null;
    function toggleFilter(emotion){
      const list = document.getElementById('records');
      if(!list) return;
      // If same filter clicked, clear it
      if(activeFilter === emotion){
        activeFilter = null;
        // show all
        Array.from(list.children).forEach(li=> li.style.display = '');
        // remove active styling
        document.querySelectorAll('.filter-emotion.active').forEach(b=> b.classList.remove('active'));
        return;
      }
      activeFilter = emotion;
      Array.from(list.children).forEach(li=>{
        const dom = (li.getAttribute('data-dominant') || '').toLowerCase();
        li.style.display = (dom === emotion.toLowerCase()) ? '' : 'none';
      });
      // highlight active buttons
      document.querySelectorAll('.filter-emotion').forEach(b=> b.classList.toggle('active', b.getAttribute('data-emotion') === emotion));
    }

    async function fetchAndRenderAggregate(){
      try{
        const resp = await fetch('/api/recent/');
        if(!resp.ok) return;
        const json = await resp.json();
        const labels = Object.keys(json.averages);
        const values = Object.values(json.averages);
        const ctx = document.getElementById('aggregateChart').getContext('2d');
        if(window.aggregateChart) window.aggregateChart.destroy();
        const colors = [ '#198754','#0d6efd','#6c757d','#dc3545','#fd7e14','#6f42c1','#20c997' ];
        window.aggregateChart = new Chart(ctx, {
          type: 'bar',
          data: {
            labels: labels.map(l=>l.charAt(0).toUpperCase()+l.slice(1)),
            datasets: [{ label: 'Average %', data: values, backgroundColor: colors, borderColor: colors, borderWidth: 1 }]
          },
          options: {
            responsive: true,
            animation: { duration: 700, easing: 'easeOutQuart' },
            plugins: { tooltip: { enabled: true, mode: 'index' }, legend: { display: false } },
            scales: { y: { beginAtZero: true, max: 100, ticks: { stepSize: 10 } } }
          }
        });
      }catch(e){
        console.warn('aggregate fetch failed', e);
      }
    }

    const refreshBtn = document.getElementById('refreshStats');
    if(refreshBtn) refreshBtn.addEventListener('click', ()=>fetchAndRenderAggregate());

    // Initialize aggregate chart
    fetchAndRenderAggregate();

  }); // End of DOMContentLoaded

})();
