@echo off
echo 🛍️ Myntra Review Analyzer - Starting Application...
echo ================================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

REM Check if app.py exists
if not exist "app.py" (
    echo ❌ Error: app.py not found
    echo Please run this script from the project directory
    pause
    exit /b 1
)

REM Install dependencies if needed
echo 📦 Checking dependencies...
python -c "import streamlit, pandas, plotly, selenium, bs4" >nul 2>&1
if errorlevel 1 (
    echo 📥 Installing dependencies...
    pip install -r requirements.txt
)

REM Start the application
echo 🚀 Launching Myntra Review Analyzer...
echo 📱 The app will open in your default web browser
echo 🔗 If it doesn't open automatically, go to: http://localhost:8501
echo ================================================

python -m streamlit run app.py

pause
