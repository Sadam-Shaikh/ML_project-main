@echo off
echo 🛍️ Myntra Review Analyzer - GitHub Repository Setup
echo =================================================

echo.
echo 📋 Current Git Status:
git status

echo.
echo 🌐 Remote Configuration:
git remote -v

echo.
echo 📦 Repository Information:
echo Repository Name: myntra-review-analyzer
echo GitHub URL: https://github.com/Sadam-Shaikh/myntra-review-analyzer
echo Local Path: %CD%

echo.
echo 🚀 Instructions to Complete Setup:
echo 1. Open your web browser
echo 2. Go to: https://github.com/Sadam-Shaikh
echo 3. Click "New repository" or the "+" button
echo 4. Repository name: myntra-review-analyzer
echo 5. Description: 🛍️ Myntra Review Analyzer - Web scraping and analysis application
echo 6. Choose Public or Private
echo 7. ⚠️  IMPORTANT: Do NOT check "Add a README file"
echo 8. ⚠️  IMPORTANT: Do NOT check "Add .gitignore"
echo 9. ⚠️  IMPORTANT: Do NOT check "Choose a license"
echo 10. Click "Create repository"

echo.
echo ⏳ Waiting for you to create the repository...
echo Press any key when you have created the repository on GitHub...
pause >nul

echo.
echo 🚀 Attempting to push to GitHub...
git push -u origin main

if %errorlevel%==0 (
    echo.
    echo ✅ SUCCESS! Code pushed to GitHub!
    echo 🌐 Repository URL: https://github.com/Sadam-Shaikh/myntra-review-analyzer
    echo.
    echo 🎉 Your Myntra Review Analyzer is now on GitHub!
    echo 📊 Features included:
    echo    • Web scraping from Myntra
    echo    • Data analysis with charts
    echo    • MongoDB integration
    echo    • Interactive Streamlit UI
    echo    • Product comparison
    echo    • Review sentiment analysis
) else (
    echo.
    echo ❌ Error pushing to GitHub. Please check:
    echo    1. Repository exists on GitHub
    echo    2. You have write access
    echo    3. Internet connection is working
    echo    4. GitHub credentials are configured
)

echo.
echo 📝 Next Steps:
echo 1. Visit your repository: https://github.com/Sadam-Shaikh/myntra-review-analyzer
echo 2. Verify all files are uploaded
echo 3. Check that README.md displays properly
echo 4. Share your repository with others!

echo.
pause
