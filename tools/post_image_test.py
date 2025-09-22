import base64
import sys
import os

IMG = os.path.join('media','uploads','capture_1758428176128.jpg')
URL = 'http://127.0.0.1:8000/analyze/'

if not os.path.exists(IMG):
    print('Image not found:', IMG)
    sys.exit(2)

with open(IMG,'rb') as f:
    data = f.read()
    b64 = base64.b64encode(data).decode('ascii')
    data_url = 'data:image/jpeg;base64,' + b64

# Try requests first
try:
    import requests
    resp = requests.post(URL, data={'image_data': data_url})
    print('status', resp.status_code)
    try:
        print(resp.json())
    except Exception:
        print('non-json response:', resp.text[:500])
except Exception as e:
    print('requests not available or failed:', e)
    # fallback to urllib
    try:
        from urllib import request
        import urllib.parse
        data = urllib.parse.urlencode({'image_data': data_url}).encode()
        req = request.Request(URL, data=data)
        with request.urlopen(req) as r:
            body = r.read().decode('utf-8')
            print('status', r.getcode())
            print(body[:1000])
    except Exception as e2:
        print('urllib fallback failed:', e2)
        sys.exit(3)
