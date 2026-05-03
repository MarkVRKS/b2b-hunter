@echo off
echo ========================================
echo   Lead Parser Pro - Starting Server
echo ========================================
echo.
cd /d "%~dp0"
echo Installing dependencies...
pip install -r requirements.txt --quiet
echo.
echo Starting Flask server...
echo.
echo Server will be available at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
python backend/app.py
pause
