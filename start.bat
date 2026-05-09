@echo off
REM Healthcare AI Web App - Quick Start Script for Windows

echo.
echo 🏥 Healthcare AI Web App - Starting...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed. Please install Node.js 18 or higher.
    pause
    exit /b 1
)

echo ✅ Python and Node.js are installed
echo.

REM Start backend
echo 🚀 Starting backend server...
cd backend_v2

REM Check if virtual environment exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies if needed
if not exist "venv\installed" (
    echo 📦 Installing backend dependencies...
    pip install -r requirements.txt
    echo. > venv\installed
)

REM Create dummy models if they don't exist
if not exist "models\diabetes_model.pkl" (
    echo 🤖 Creating ML models...
    python create_dummy_models.py
)

REM Start backend server in new window
echo ✅ Backend starting on http://localhost:8000
start "Healthcare AI Backend" cmd /k "venv\Scripts\activate.bat && python main.py"

cd ..

REM Wait for backend to start
echo ⏳ Waiting for backend to be ready...
timeout /t 3 /nobreak >nul

REM Start frontend
echo.
echo 🚀 Starting frontend server...

REM Install frontend dependencies if needed
if not exist "node_modules" (
    echo 📦 Installing frontend dependencies...
    call npm install
)

echo ✅ Frontend starting on http://localhost:3000
start "Healthcare AI Frontend" cmd /k "npm run dev"

echo.
echo ✅ Application is running!
echo.
echo 📍 URLs:
echo    Frontend: http://localhost:3000
echo    Backend:  http://localhost:8000
echo    API Docs: http://localhost:8000/docs
echo.
echo Close the terminal windows to stop the servers
echo.
pause
