@echo off
echo ==============================================
echo          PHOENIX AI - STARTUP SCRIPT          
echo ==============================================

echo [1/2] Starting Backend Brain...
start cmd /k "cd backend && pip install -r requirements.txt && python main.py"

echo [2/2] Starting Frontend Dashboard...
start cmd /k "cd frontend && npm install && npm run dev"

echo.
echo ==============================================
echo   Phoenix AI is initializing in the background. 
echo   Check the opened command windows for logs.
echo ==============================================
pause
