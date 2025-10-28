@echo off
set GOOGLE_APPLICATION_CREDENTIALS="C:\Users\shaid\Desktop\New GAIA Env\KKT-Test-1\credentials.json"

echo Starting backend server with Google Cloud credentials...
python -m uvicorn backend.main:app --reload --log-level debug
