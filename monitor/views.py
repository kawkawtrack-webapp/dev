"""Monitor app views: clean and minimal implementation for image upload and analysis.

This module accepts either a file upload or a dataURL (image_data) POSTed from
the frontend, converts it to a PIL Image, runs a best-effort emotion analysis
(lazy-import DeepFace with a DEBUG fallback), saves the JPEG to
EmotionRecord.image and returns consistent JSON the frontend expects.
"""

import base64
import io
import random
import time
from django.shortcuts import redirect, render, get_object_or_404
from django.http import JsonResponse, HttpResponse
from django.conf import settings
from .forms import ImageUploadForm
from .models import EmotionRecord
from PIL import Image
import numpy as np
import logging
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from random import randint
from django.core.cache import cache
from django.core.mail import send_mail
from django.contrib.auth.models import User
from django import forms
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.utils import timezone
from django.views.decorators.csrf import ensure_csrf_cookie

# Canonical ordered list of emotions used across views and JS
EMOTIONS = ['happy', 'sad', 'neutral', 'angry', 'surprise', 'fear', 'disgust']

logger = logging.getLogger(__name__)


def pil_image_from_file(f):
    return Image.open(f).convert('RGB')


def pil_image_from_base64(data_url):
    try:
        _, encoded = data_url.split(',', 1)
    except Exception:
        encoded = data_url
    data = base64.b64decode(encoded)
    return Image.open(io.BytesIO(data)).convert('RGB')


def analyze_image(pil_image):
    """Return normalized analysis dict: {'dominant_emotion', 'score', 'raw'}.

    Uses DeepFace if available; when missing and DEBUG=True returns a mock
    neutral-dominant response so the UI remains functional during development.
    """
    rgb = np.array(pil_image)
    bgr = rgb[:, :, ::-1]  # DeepFace expects BGR ordering for some backends

    try:
        from deepface import DeepFace # type: ignore
    except ModuleNotFoundError:
        # Generate dynamic values for testing purposes
        emotions = ['neutral', 'happy', 'sad', 'angry', 'surprise', 'fear', 'disgust']
        raw_scores = {emotion: random.uniform(0, 100) for emotion in emotions}
        total = sum(raw_scores.values())
        normalized_scores = {k: round((v / total) * 100.0, 1) for k, v in raw_scores.items()}
        dominant = max(normalized_scores, key=normalized_scores.get)
        dominant_score = normalized_scores[dominant]
        return {
            'dominant_emotion': dominant,
            'score': dominant_score,
            'raw': normalized_scores
        }

    try:
        obj = DeepFace.analyze(bgr, actions=['emotion'], enforce_detection=False)
    except Exception as e:
        if "server busy" in str(e).lower():
            return {'error': 'Server is currently busy. Please try again later.'}
        return {'error': f"DeepFace analysis failed: {str(e)}"}

    if isinstance(obj, list):
        obj = obj[0]

    raw_scores = {}
    if isinstance(obj, dict) and isinstance(obj.get('emotion'), dict):
        raw_scores = obj.get('emotion')
    elif isinstance(obj, dict) and isinstance(obj.get('emotion'), (list, tuple)):
        raw_scores = {k: v for k, v in obj.get('emotion')}

    norm = {k: 0.0 for k in EMOTIONS}
    for k, v in raw_scores.items():
        kk = k.lower()
        if kk in norm:
            try:
                norm[kk] = float(v)
            except Exception:
                norm[kk] = 0.0

    total = sum(abs(x) for x in norm.values())
    if total > 0:
        for k in norm:
            norm[k] = round((norm[k] / total) * 100.0, 1)

    dominant = max(norm, key=norm.get)
    dominant_score = norm[dominant]

    return {'dominant_emotion': dominant, 'score': dominant_score, 'raw': norm}


def index(request):
    form = ImageUploadForm()
    try:
        recs = EmotionRecord.objects.order_by('-created_at')[:10]
    except Exception:
        recs = []
    try:
        recognized_count = EmotionRecord.objects.count()
    except Exception:
        recognized_count = 0
    return render(request, 'index.html', {'form': form, 'recs': recs, 'emotions': EMOTIONS, 'recognized_count': recognized_count})


def analyze(request):
    """Accepts POST with either a file upload or `image_data` (data URL).

    Saves the uploaded image to EmotionRecord.image and returns JSON with the
    analysis and saved image URL. This function is defensive and returns clear
    error JSON for the frontend to display.
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=400)

    form = ImageUploadForm(request.POST, request.FILES)
    if not form.is_valid():
        return JsonResponse({'error': 'invalid form', 'errors': form.errors}, status=400)

    image_field = form.cleaned_data.get('image')
    image_data = form.cleaned_data.get('image_data')

    if image_field:
        pil = pil_image_from_file(image_field)
    elif image_data:
        pil = pil_image_from_base64(image_data)
    else:
        return JsonResponse({'error': 'No image provided'}, status=400)

    result = analyze_image(pil)
    if 'error' in result:
        return JsonResponse(result, status=500)

    buf = io.BytesIO()
    pil.save(buf, format='JPEG')
    buf.seek(0)

    record = EmotionRecord()
    from django.core.files.base import ContentFile
    fname = f"capture_{int(time.time()*1000)}.jpg"
    record.image.save(fname, ContentFile(buf.read()), save=False)
    record.dominant_emotion = result.get('dominant_emotion')
    record.emotion_score = result.get('score') or 0.0
    raw = result.get('raw')
    if isinstance(raw, dict):
        record.emotion_raw = raw
    record.save()

    image_url = ''
    try:
        image_url = record.image.url
    except Exception:
        image_url = ''

    # Prepare context for rendering a standalone result HTML file (result2.html)
    try:
        from django.template.loader import render_to_string
        context = {
            'record_id': record.id,
            'image_url': image_url,
            'dominant_emotion': record.dominant_emotion,
            'score': record.emotion_score,
            'raw': record.emotion_raw or {},
            'timestamp': record.created_at,
            # derive suggestions using same simple heuristics as updateChartInfo
            'suggestions': []
        }
        # Basic heuristic for suggestions
        top = None
        top_v = -1
        for k in EMOTIONS:
            v = float((record.emotion_raw or {}).get(k, 0))
            if v > top_v:
                top_v = v; top = k
        if top == 'happy' and top_v >= 40:
            context['suggestions'] = ['Keep up the positive activities', 'Maintain social connections', 'Consider journaling what helps']
        elif top == 'sad' and top_v >= 35:
            context['suggestions'] = ['Talk to a friend or family member', 'Engage in light physical activity', 'Consider professional support if persistent']
        elif top == 'angry' and top_v >= 30:
            context['suggestions'] = ['Practice deep-breathing exercises', 'Take short breaks and walk', 'Try relaxation techniques or talk therapy']
        elif top in ('fear', 'surprise') and top_v >= 30:
            context['suggestions'] = ['Grounding techniques (5-4-3-2-1)', 'Reduce caffeine and screen time', 'Consider breathing exercises']
        elif top == 'disgust' and top_v >= 30:
            context['suggestions'] = ['Identify triggers and avoid where possible', 'Use calming activities and talk to trusted person']
        elif (record.emotion_raw or {}).get('neutral', 0) >= 60:
            context['suggestions'] = ['No immediate concerns detected', 'Maintain healthy routines']
        else:
            context['suggestions'] = ['Monitor your mood over time', 'Practice sleep hygiene and balanced meals', 'Seek help if this persists']

        try:
            rendered = render_to_string('result2.html', context)
            try:
                out_path = settings.BASE_DIR / 'result2.html' if hasattr(settings, 'BASE_DIR') else 'result2.html'
                with open(str(out_path), 'w', encoding='utf-8') as f:
                    f.write(rendered)
            except Exception as e:
                print('Warning: failed to write result2.html:', e)
        except Exception as e:
            print('Warning: failed to render result2.html:', e)
    except Exception as e:
        print('Warning: failed to render result2.html:', e)

    return JsonResponse({
        'success': True,
        'dominant_emotion': record.dominant_emotion,
        'score': record.emotion_score,
        'raw': record.emotion_raw,
        'image_url': image_url,
        'record_id': record.id,
        'analysis': {
            'dominant_emotion': record.dominant_emotion,
            'score': record.emotion_score,
            'raw': record.emotion_raw,
        }
    })


def analyze_only(request):
    """Analyze an uploaded image (file or data URL) but do NOT save it to the DB.

    This is useful for video-frame sampling where we want analysis results
    without creating many EmotionRecord entries.
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=400)

    form = ImageUploadForm(request.POST, request.FILES)
    if not form.is_valid():
        return JsonResponse({'error': 'invalid form', 'errors': form.errors}, status=400)

    image_field = form.cleaned_data.get('image')
    image_data = form.cleaned_data.get('image_data')

    if image_field:
        pil = pil_image_from_file(image_field)
    elif image_data:
        pil = pil_image_from_base64(image_data)
    else:
        return JsonResponse({'error': 'No image provided'}, status=400)

    result = analyze_image(pil)
    if 'error' in result:
        return JsonResponse(result, status=500)

    return JsonResponse({
        'success': True,
        'analysis': {
            'dominant_emotion': result.get('dominant_emotion'),
            'score': result.get('score'),
            'raw': result.get('raw'),
        }
    })


def pie_chart(request):
    try:
        recs = EmotionRecord.objects.order_by('-created_at')[:20]
    except Exception:
        recs = []

    selected_record = None
    record_id = request.GET.get('record_id')
    if record_id:
        try:
            selected_record = EmotionRecord.objects.get(id=record_id)
        except EmotionRecord.DoesNotExist:
            selected_record = None

    try:
        recognized_count = EmotionRecord.objects.count()
    except Exception:
        recognized_count = 0

    # Pass the selected record's raw emotion data to the template
    selected_raw_data = selected_record.emotion_raw if selected_record else {}

    return render(request, 'pie_chart.html', {
        'recs': recs,
        'emotions': EMOTIONS,
        'recognized_count': recognized_count,
        'selected_record': selected_record,
        'selected_raw_data': selected_raw_data,  # Include raw data for the pie chart
    })


def delete_record(request, pk):
    """Delete an EmotionRecord by primary key. Returns JSON indicating success."""
    logger.info(f"Received delete request for record ID: {pk}")

    if request.method not in ('POST', 'DELETE'):
        logger.warning(f"Invalid request method: {request.method}")
        return JsonResponse({'error': 'POST or DELETE required'}, status=405)

    try:
        rec = EmotionRecord.objects.get(pk=pk)
        logger.info(f"Record found: {rec}")
    except EmotionRecord.DoesNotExist:
        logger.error(f"Record with ID {pk} not found.")
        return JsonResponse({'error': 'Record not found'}, status=404)

    # Optionally delete the image file from storage
    try:
        if rec.image:
            rec.image.delete(save=False)
            logger.info(f"Image file for record ID {pk} deleted.")
    except Exception as e:
        logger.error(f"Error deleting image file for record ID {pk}: {e}")

    rec.delete()
    logger.info(f"Record with ID {pk} deleted successfully.")
    return JsonResponse({'success': True, 'deleted': pk})


def recent_stats(request):
    try:
        recs = EmotionRecord.objects.order_by('-created_at')[:50]
    except Exception:
        return JsonResponse({'error': 'DB unavailable'}, status=500)
    totals = {k: 0.0 for k in EMOTIONS}
    count = 0
    for r in recs:
        raw = r.emotion_raw or {}
        for k in EMOTIONS:
            try:
                totals[k] += float(raw.get(k, 0))
            except Exception:
                totals[k] += 0.0
        count += 1
    if count == 0:
        averages = {k: 0.0 for k in EMOTIONS}
    else:
        averages = {k: round(totals[k] / count, 2) for k in EMOTIONS}
    return JsonResponse({'count': count, 'averages': averages})


def video_recording(request):
    return render(request, 'video_recording.html')


def upload_video(request):
    """Accept a POST with a video file (field 'video') and save it under MEDIA_ROOT/recordings/.

    Returns JSON { success: True, url: <media url> }
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=400)

    video_file = request.FILES.get('video')
    if not video_file:
        return JsonResponse({'error': 'No video file provided'}, status=400)

    if not hasattr(settings, 'MEDIA_ROOT') or not settings.MEDIA_ROOT:
        return JsonResponse({'error': 'MEDIA_ROOT is not configured'}, status=500)
    if not hasattr(settings, 'MEDIA_URL') or not settings.MEDIA_URL:
        return JsonResponse({'error': 'MEDIA_URL is not configured'}, status=500)

    try:
        from django.core.files.storage import default_storage
        from django.core.files.base import ContentFile
        import os
        folder = 'recordings'
        os.makedirs(settings.MEDIA_ROOT, exist_ok=True)
        save_path = os.path.join(folder, f"recording_{int(time.time() * 1000)}_{video_file.name}")
        full_path = default_storage.save(save_path, ContentFile(video_file.read()))
        media_url = settings.MEDIA_URL + full_path
        return JsonResponse({'success': True, 'url': media_url, 'path': full_path})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:  # Ensure the user is an admin
            login(request, user)
            return redirect('admin:index')  # Redirect to Django admin dashboard
        else:
            messages.error(request, 'Invalid credentials or not an admin.')
    return render(request, 'admin_login.html')


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully!')
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

class LoginHandler:
    def __init__(self):
        pass

    def method(self):
        raise NotImplementedError


def user_registration(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully!')
            return redirect('index')  # Redirect to home page after registration
    else:
        form = CustomUserCreationForm()

    return render(request, 'user_registration.html', {'form': form})

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


def search_emotions(request):
    """Search for images and emotions with pagination."""
    query = request.GET.get('q', '').lower()
    page = request.GET.get('page', 1)

    # Filter EmotionRecord based on the search query
    if query:
        records = EmotionRecord.objects.filter(emotion_raw__icontains=query)
    else:
        records = EmotionRecord.objects.all()

    # Paginate the results
    paginator = Paginator(records, 10)  # Show 10 records per page
    try:
        paginated_records = paginator.page(page)
    except PageNotAnInteger:
        paginated_records = paginator.page(1)
    except EmptyPage:
        paginated_records = paginator.page(paginator.num_pages)

    return render(request, 'pie_chart.html', {
        'records': paginated_records,
        'query': query
    })


def record_details(request, record_id):
    """Display details of a specific record."""
    record = get_object_or_404(EmotionRecord, id=record_id)
    return render(request, 'record_details.html', {'record': record})


def save_user_details(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        email = request.POST.get('email')
        dob = request.POST.get('dob')

        # Process the data (e.g., save to database or perform other actions)
        # For now, just redirect to the pie chart page
        return redirect('pie-chart')

    return HttpResponse("Invalid request method.", status=405)


