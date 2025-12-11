# Market Sentiment Analyzer - Démarrage rapide
# Script PowerShell pour lancer le backend et le frontend

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "  Market Sentiment Analyzer - Démarrage" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Fonction pour démarrer le backend
function Start-Backend {
    Write-Host "[1/2] Démarrage du Backend FastAPI..." -ForegroundColor Yellow
    Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\backend'; if (-not (Test-Path '.\venv')) { python -m venv venv }; .\venv\Scripts\Activate.ps1; pip install -r requirements.txt; python main.py"
}

# Fonction pour démarrer le frontend
function Start-Frontend {
    Write-Host "[2/2] Démarrage du Frontend Angular..." -ForegroundColor Yellow
    Start-Sleep -Seconds 2
    Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\frontend'; npm install; npm start"
}

# Démarrer les services
Start-Backend
Start-Frontend

Write-Host ""
Write-Host "================================================" -ForegroundColor Green
Write-Host "  Les serveurs démarrent..." -ForegroundColor Green
Write-Host "  Backend:  http://localhost:8000" -ForegroundColor White
Write-Host "  Frontend: http://localhost:4200" -ForegroundColor White
Write-Host "  API Docs: http://localhost:8000/docs" -ForegroundColor White
Write-Host "================================================" -ForegroundColor Green
Write-Host ""
Write-Host "Appuyez sur une touche pour fermer..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
