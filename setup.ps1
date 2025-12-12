# Quick Setup Script for Project_Intelligent_Demand_Forecasting
# Run this script to initialize the project

Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 59) -ForegroundColor Cyan
Write-Host "  Supply Chain AI - Project Setup" -ForegroundColor Yellow
Write-Host ("=" * 60) -ForegroundColor Cyan

# Navigate to project directory
Set-Location $PSScriptRoot

# Create virtual environment
Write-Host "`n[1/5] Creating virtual environment..." -ForegroundColor Green
python -m venv venv
Write-Host "[OK] Virtual environment created" -ForegroundColor Green

# Activate virtual environment
Write-Host "`n[2/5] Activating virtual environment..." -ForegroundColor Green
& "venv\Scripts\Activate.ps1"
Write-Host "[OK] Virtual environment activated" -ForegroundColor Green

# Install dependencies
Write-Host "`n[3/5] Installing dependencies (this may take a few minutes)..." -ForegroundColor Green
pip install --upgrade pip
pip install -r requirements.txt
Write-Host "[OK] Dependencies installed" -ForegroundColor Green

# Create .env file from example
Write-Host "`n[4/5] Setting up environment variables..." -ForegroundColor Green
if (!(Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "[OK] .env file created from template" -ForegroundColor Green
    Write-Host "    Remember to update API keys in .env file!" -ForegroundColor Yellow
} else {
    Write-Host "[SKIP] .env file already exists" -ForegroundColor Yellow
}

# Generate synthetic data
Write-Host "`n[5/5] Generating synthetic demand data..." -ForegroundColor Green
python src/data_gen/demand_generator.py
Write-Host "[OK] Synthetic data generated" -ForegroundColor Green

Write-Host "`n" -NoNewline
Write-Host ("=" * 60) -ForegroundColor Cyan
Write-Host "  Setup Complete!" -ForegroundColor Green
Write-Host ("=" * 60) -ForegroundColor Cyan

Write-Host "`nNext Steps:" -ForegroundColor Yellow
Write-Host "  1. Update API keys in .env file"
Write-Host "  2. Train the forecasting model:"
Write-Host "     python src/ml/train.py"
Write-Host "  3. Launch the Control Tower dashboard:"
Write-Host "     streamlit run src/app/dashboard.py"
Write-Host ""
