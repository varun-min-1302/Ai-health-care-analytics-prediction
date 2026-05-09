# Healthcare AI Backend Startup Script for Windows PowerShell

Write-Host ""
Write-Host "Healthcare AI Backend - Starting..." -ForegroundColor Cyan
Write-Host ""

# Navigate to backend directory
Set-Location backend_v2

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.8 or higher from https://www.python.org/" -ForegroundColor Yellow
    pause
    exit 1
}

# Create virtual environment if it doesn't exist
if (-not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Failed to create virtual environment" -ForegroundColor Red
        pause
        exit 1
    }
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Install dependencies
if (-not (Test-Path "venv\installed.txt")) {
    Write-Host "Installing dependencies (this may take a few minutes)..." -ForegroundColor Yellow
    pip install --upgrade pip
    pip install -r requirements.txt
    if ($LASTEXITCODE -eq 0) {
        New-Item -Path "venv\installed.txt" -ItemType File -Force | Out-Null
        Write-Host "Dependencies installed successfully" -ForegroundColor Green
    } else {
        Write-Host "Failed to install dependencies" -ForegroundColor Red
        pause
        exit 1
    }
}

# Create ML models if they don't exist
if (-not (Test-Path "models\diabetes_model.pkl")) {
    Write-Host "Creating ML models..." -ForegroundColor Yellow
    python create_dummy_models.py
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Failed to create models" -ForegroundColor Red
        pause
        exit 1
    }
}

# Start the backend server
Write-Host ""
Write-Host "Starting FastAPI backend server..." -ForegroundColor Green
Write-Host "Backend: http://localhost:8000" -ForegroundColor Cyan
Write-Host "API Docs: http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

python main.py