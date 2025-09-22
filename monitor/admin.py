from django.contrib import admin
from .models import EmotionRecord

@admin.register(EmotionRecord)
class EmotionRecordAdmin(admin.ModelAdmin):
    list_display = ('dominant_emotion', 'emotion_score', 'created_at')
