#!/usr/bin/env python3
"""
Simple smoke-test for the Emotion Monitor devserver. Run this after `python manage.py runserver`.
It requests a few pages and prints status codes plus a short snippet of the response body to help debugging.
"""
import sys
import argparse

try:
    import requests
except Exception:
    print("This script requires the 'requests' package. Install with: pip install requests")
    sys.exit(2)


def fetch(url, path):
    full = url.rstrip('/') + '/' + path.lstrip('/')
    print(f"GET {full}")
    try:
        r = requests.get(full, timeout=10)
    except Exception as e:
        print(f"  Request failed: {e}")
        return
    print(f"  Status: {r.status_code} {r.reason}")
    txt = r.text or ''
    print('  Body preview:')
    print('  ' + '\n  '.join(txt.strip().splitlines()[:20])[:2000])
    print('-' * 60)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--base', default='http://127.0.0.1:8000', help='Base URL of running devserver')
    args = p.parse_args()

    fetch(args.base, '/')
    fetch(args.base, '/video-recording/')
    fetch(args.base, '/pie-chart/')
    fetch(args.base, '/upload-video/',)  # will likely be 405 or 400, but useful to see server response


if __name__ == '__main__':
    main()
