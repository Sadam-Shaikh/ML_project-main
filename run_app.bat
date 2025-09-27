@echo off
<<<<<<< HEAD
echo ===== Myntra Review Analyzer =====
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed or not in PATH.
    echo Please install Python 3.7 or higher from https://www.python.org/downloads/
    echo.
=======
echo 🛍️ Myntra Review Analyzer - Starting Application...
echo ================================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python from https://python.org
>>>>>>> 40c0eb7dddb19cbcb55e49d0ed04ea4cff3cb537
    pause
    exit /b 1
)

<<<<<<< HEAD
:: Check if virtual environment exists
if not exist .venv (
    echo Creating virtual environment...
    python -m venv .venv
)

:: Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

:: Run the Python script
echo Starting application...
python run_app.py

:: Deactivate virtual environment when done
call .venv\Scripts\deactivate.bat

pause
=======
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
>>>>>>> 40c0eb7dddb19cbcb55e49d0ed04ea4cff3cb537
