@echo off
cd /d "%~dp0"
echo =======================================
echo     Starting MetalAlert AI...
echo =======================================

echo.
echo Starting Backend (FastAPI)...
start "MetalAlert Backend" cmd /k "cd backend && echo Installing backend requirements... && pip install -r requirements.txt && echo Starting FastAPI server... && uvicorn main:app --reload --host 0.0.0.0"

echo.
echo Starting Frontend (Next.js)...
start "MetalAlert Frontend" cmd /k "cd frontend && echo Installing frontend dependencies... && npm install && echo Starting Next.js development server... && npm run dev"

echo.
echo Waiting for servers to start before opening browser...
timeout /t 15

echo Opening MetalAlert AI in your default browser...
start http://localhost:3000

echo.
echo Both services are starting up in new windows!
echo Keep those command windows open to keep the servers running.
echo.
pause
