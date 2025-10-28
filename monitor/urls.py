from django.urls import path
from . import views
from .views import admin_login, record_details, pie_chart, save_user_details

urlpatterns = [
    path('', views.index, name='index'),
    path('analyze/', views.analyze, name='analyze'),
    path('analyze-only/', views.analyze_only, name='analyze_only'),
    path('api/recent/', views.recent_stats, name='recent_stats'),
    path('pie-chart/', pie_chart, name='pie-chart'),
    path('delete/<int:pk>/', views.delete_record, name='delete_record'),
    path('video-recording/', views.video_recording, name='video_recording'),
    path('upload-video/', views.upload_video, name='upload_video'),
    path('admin-login/', admin_login, name='admin-login'),
    path('record/<int:record_id>/', record_details, name='record-details'),
    path('search-emotions/', views.search_emotions, name='search-emotions'),
    path('save-user-details/', save_user_details, name='save_user_details'),
]
