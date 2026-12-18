# Instala todo lo necesario en Windows (PowerShell), dentro de la carpeta agente-ia
$ErrorActionPreference = 'Stop'
if (-not (Get-Command py -ErrorAction SilentlyContinue)) { Write-Host 'Instala Python 3.11+ desde python.org (marca "Add to PATH")'; exit 1 }
py -m venv .venv
& .\.venv\Scripts\python.exe -m pip install --upgrade pip
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env; Write-Host 'Se creó .env: ábrelo y rellena tus valores.' }
Write-Host 'Listo. Siguiente: rellena .env, luego  .\.venv\Scripts\python.exe check_env.py'
