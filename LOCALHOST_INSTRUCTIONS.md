# Myntra Review Analyzer - Localhost Instructions

## Issue: Localhost Connection Refused

If you're experiencing a "Connection Refused" error when trying to access the application locally, follow these instructions to fix the issue.

## Solution

### Option 1: Run the Simplified Application

A simplified version of the application has been created to test the connection. This version doesn't require all the dependencies and will help verify if the localhost connection is working.

```bash
python simple_app.py
```

This will start a basic Flask server at http://127.0.0.1:5000 that you can access in your browser.

### Option 2: Modify the Host Address

The original application was configured to use '0.0.0.0' as the host, which might cause issues on some systems. The application has been updated to use '127.0.0.1' instead.

1. Make sure you're in the project root directory
2. Run the application using one of these methods:

   a. Using the run_app.py script (recommended):
   ```bash
   python run_app.py
   ```

   b. Using the run_app.bat file (Windows only):
   ```bash
   run_app.bat
   ```

   c. Running the Flask app directly:
   ```bash
   cd src
   python app.py
   ```

3. Access the application at http://127.0.0.1:5000

## Troubleshooting

If you're still experiencing issues:

1. Check if port 5000 is already in use by another application
2. Ensure you have all the required dependencies installed:
   ```bash
   pip install -r requirements.txt
   ```
3. Make sure you have the necessary NLTK data downloaded:
   ```python
   import nltk
   nltk.download('vader_lexicon')
   nltk.download('punkt')
   nltk.download('stopwords')
   ```
4. Check your firewall settings to ensure it's not blocking the connection

## Note on Dependencies

The full application requires several dependencies that might be challenging to install on some systems. If you're having trouble with the dependencies, consider using a virtual environment or Docker container.