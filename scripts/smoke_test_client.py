import os
import django
from django.test import Client
os.environ.setdefault('DJANGO_SETTINGS_MODULE','emomonitor.settings')
django.setup()
client = Client()
print('GET / ->', client.get('/').status_code)
print('GET /pie-chart/ ->', client.get('/pie-chart/').status_code)
