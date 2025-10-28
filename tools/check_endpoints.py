import urllib.request, urllib.error, json

def check_home():
    url = 'http://127.0.0.1:8000/'
    try:
        with urllib.request.urlopen(url, timeout=5) as r:
            print('GET / status', r.status)
            data = r.read(300)
            print('body snippet:', data.decode('utf-8', errors='ignore')[:200])
    except Exception as e:
        print('GET / failed:', type(e).__name__, e)

def check_analyze_get():
    url = 'http://127.0.0.1:8000/analyze/'
    req = urllib.request.Request(url, method='GET')
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            print('GET /analyze/ unexpected status', r.status)
    except urllib.error.HTTPError as e:
        print('GET /analyze/ expected HTTPError', e.code)
    except Exception as e:
        print('GET /analyze/ failed:', type(e).__name__, e)

def check_analyze_post_empty():
    url = 'http://127.0.0.1:8000/analyze/'
    req = urllib.request.Request(url, data=b'', method='POST')
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            print('POST /analyze/ unexpected status', r.status)
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8', errors='ignore')
        print('POST /analyze/ HTTPError', e.code, 'body snippet:', body[:200])
    except Exception as e:
        print('POST /analyze/ failed:', type(e).__name__, e)

if __name__ == '__main__':
    check_home()
    check_analyze_get()
    check_analyze_post_empty()
