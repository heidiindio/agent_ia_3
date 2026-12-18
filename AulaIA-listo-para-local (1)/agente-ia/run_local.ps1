# Arranca la app en http://localhost:8000
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe build_ui.py
Start-Process 'http://localhost:8000'
& .\.venv\Scripts\python.exe -m uvicorn api.index:app --reload --port 8000
