# Gera o executável do release em dist\BTDAWN-PTBR.exe.
# Uso: powershell -ExecutionPolicy Bypass -File tools\build-release.ps1

$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)

python -m pip install -r requirements.txt pyinstaller
if ($LASTEXITCODE -ne 0) { throw "pip install falhou" }

python -m PyInstaller `
    --noconfirm `
    --clean `
    --onefile `
    --console `
    --name BTDAWN-PTBR `
    --add-data "data/pt-BR.json;data" `
    --paths "." `
    --collect-all UnityPy `
    installer_main.py
if ($LASTEXITCODE -ne 0) { throw "PyInstaller falhou" }

Get-FileHash "dist\BTDAWN-PTBR.exe" -Algorithm SHA256 | Format-List
