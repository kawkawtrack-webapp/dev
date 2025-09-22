from django.db import models
from django.utils.timezone import now


class EmotionRecord(models.Model):
    image = models.ImageField(upload_to='uploads/')
    dominant_emotion = models.CharField(max_length=50)
    emotion_score = models.FloatField(null=True, blank=True)
    # store raw emotion scores (e.g. {'happy': 34.5, 'sad': 10.2, ...})
    emotion_raw = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.dominant_emotion} @ {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}"
