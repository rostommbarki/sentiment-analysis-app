@echo off
echo ================================================
echo   Market Sentiment Analyzer - Demarrage
echo ================================================
echo.

echo [1/2] Demarrage du Backend FastAPI...
cd backend
start cmd /k "python -m venv venv && .\venv\Scripts\Activate.ps1 && pip install -r requirements.txt && python main.py"

echo.
echo [2/2] Demarrage du Frontend Angular...
cd ..\frontend
start cmd /k "npm install && npm start"

echo.
echo ================================================
echo   Les serveurs demarrent...
echo   Backend:  http://localhost:8000
echo   Frontend: http://localhost:4200
echo   API Docs: http://localhost:8000/docs
echo ================================================
echo.
echo Appuyez sur une touche pour fermer cette fenetre...
pause > nul
