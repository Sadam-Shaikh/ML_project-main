<<<<<<< HEAD
import os
import sys
import subprocess
import webbrowser
import time
=======
#!/usr/bin/env python3
"""
Myntra Review Analyzer - Runner Script
This script starts the Streamlit application for the Myntra Review Analyzer.
"""

import subprocess
import sys
import os
>>>>>>> 40c0eb7dddb19cbcb55e49d0ed04ea4cff3cb537

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
<<<<<<< HEAD
        import flask
        import pandas
        import nltk
        import plotly
        import requests
        import bs4
        return True
    except ImportError:
        return False

def install_dependencies():
    """Install required dependencies"""
    print("Installing dependencies...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    print("Dependencies installed successfully!")

def download_nltk_data():
    """Download required NLTK data"""
    import nltk
    print("Downloading NLTK data...")
    nltk.download('vader_lexicon')
    nltk.download('punkt')
    nltk.download('stopwords')
    print("NLTK data downloaded successfully!")

def start_application():
    """Start the Flask application"""
    print("Starting Myntra Review Analyzer...")
    os.chdir('src')
    
    # Start the Flask app in a new process
    flask_process = subprocess.Popen(
        [sys.executable, "-m", "flask", "run", "--host=127.0.0.1", "--port=5000"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env={**os.environ, 'FLASK_APP': 'app.py', 'FLASK_ENV': 'development'}
    )
    
    # Wait for the server to start
    print("Waiting for server to start...")
    time.sleep(2)
    
    # Open the browser
    webbrowser.open('http://127.0.0.1:5000')
    
    print("\nMyntra Review Analyzer is running!")
    print("Access the application at: http://127.0.0.1:5000")
    print("Press Ctrl+C to stop the server")
    
    try:
        # Keep the script running and display Flask output
        while True:
            output = flask_process.stdout.readline()
            if output:
                print(output.strip())
            error = flask_process.stderr.readline()
            if error:
                print(f"ERROR: {error.strip()}")
            
            # Check if process is still running
            if flask_process.poll() is not None:
                print("Server stopped unexpectedly!")
                break
                
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("\nStopping server...")
        flask_process.terminate()
        print("Server stopped.")

def main():
    print("\n===== Myntra Review Analyzer =====\n")
    
    # Check if dependencies are installed
    if not check_dependencies():
        print("Required dependencies not found.")
        install_dependencies()
    
    # Download NLTK data
    try:
        download_nltk_data()
    except Exception as e:
        print(f"Error downloading NLTK data: {e}")
        print("Continuing anyway...")
    
    # Start the application
    start_application()

if __name__ == "__main__":
    main()
=======
        import streamlit
        import pandas
        import plotly
        import selenium
        import bs4
        print("✅ All required dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def main():
    """Main function to run the application"""
    print("🛍️ Starting Myntra Review Analyzer...")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("app.py"):
        print("❌ Error: app.py not found. Please run this script from the project directory.")
        sys.exit(1)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    print("🚀 Launching the application...")
    print("📱 The app will open in your default web browser")
    print("🔗 If it doesn't open automatically, go to: http://localhost:8501")
    print("=" * 50)
    
    try:
        # Run the Streamlit app
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"], check=True)
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running the application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
>>>>>>> 40c0eb7dddb19cbcb55e49d0ed04ea4cff3cb537
