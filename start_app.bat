@echo off
echo 🛍️ Starting Myntra Review Analyzer...
echo ================================================

REM Set the environment variable to skip the email prompt
set STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

REM Start the application
echo 🚀 Launching the application...
echo 📱 The app will open in your default web browser
echo 🔗 If it doesn't open automatically, go to: http://localhost:8501
echo ================================================

python -m streamlit run app.py --server.port 8501 --server.headless false

pause
