# How to Start the KawKaw Track Backend Server

If you're experiencing Python path issues like "No Python at 'C:\Users\DELL\AppData\Local\Programs\Python\Python39\python.exe'", use one of these startup scripts instead:

## Option 1: Batch File (Recommended for Windows Command Prompt)

1. Open Command Prompt (cmd)
2. Navigate to the backend directory:
   ```
   cd C:\Users\shaid\Desktop\kkt-web\backend
   ```
3. Run the batch file:
   ```
   start_server.bat
   ```

## Option 2: PowerShell Script (Recommended for PowerShell)

1. Open PowerShell
2. Navigate to the backend directory:
   ```
   cd C:\Users\shaid\Desktop\kkt-web\backend
   ```
3. Run the PowerShell script:
   ```
   .\start_server.ps1
   ```
   *Note: If you get execution policy errors, run: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`*

## What These Scripts Do

Both scripts will:
1. Automatically find a working Python installation on your system
2. Check for and install required packages (uvicorn, fastapi, sqlalchemy)
3. Start the server with the correct Python path

## Common Python Locations Checked

- System PATH Python
- `C:\Users\[USERNAME]\AppData\Local\Programs\Python\Python310\python.exe`
- `C:\Users\[USERNAME]\AppData\Local\Programs\Python\Python39\python.exe`
- `C:\Users\[USERNAME]\AppData\Local\Programs\Python\Python311\python.exe`
- `C:\Python39\python.exe`
- `C:\Python310\python.exe`
- `C:\Python311\python.exe`

## Troubleshooting

If the scripts still can't find Python:

1. **Install Python**: Download from https://www.python.org/downloads/
2. **Add to PATH**: During installation, check "Add Python to PATH"
3. **Manual Path**: Edit the script and add your Python path directly

## Server Arguments

You can pass arguments to the server:
```
start_server.bat --port 8080
start_server.ps1 --port 8080
```

## Default Server URL

Once started, the server will be available at: http://localhost:8000