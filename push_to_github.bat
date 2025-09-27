@echo off
echo 🚀 Myntra Review Analyzer - GitHub Push Script
echo ================================================

echo.
echo 📋 Current Status:
git status

echo.
echo 🌐 Remote Configuration:
git remote -v

echo.
echo 📦 Ready to push to GitHub!
echo.
echo ⚠️  IMPORTANT: Make sure you have created the repository on GitHub first:
echo    1. Go to https://github.com/Sadam-Shaikh
echo    2. Click "New repository"
echo    3. Name it: myntra-review-analyzer
echo    4. Do NOT initialize with README (we already have one)
echo    5. Click "Create repository"
echo.

set /p confirm="Have you created the repository on GitHub? (y/n): "
if /i "%confirm%"=="y" (
    echo.
    echo 🚀 Pushing to GitHub...
    git push -u origin main
    
    if %errorlevel%==0 (
        echo.
        echo ✅ SUCCESS! Code pushed to GitHub!
        echo 🌐 Repository URL: https://github.com/Sadam-Shaikh/myntra-review-analyzer
        echo.
        echo 🎉 Your Myntra Review Analyzer is now on GitHub!
    ) else (
        echo.
        echo ❌ Error pushing to GitHub. Please check:
        echo    1. Repository exists on GitHub
        echo    2. You have write access
        echo    3. Internet connection is working
    )
) else (
    echo.
    echo 📝 Please create the repository on GitHub first, then run this script again.
    echo.
    echo 🔗 Go to: https://github.com/Sadam-Shaikh
)

echo.
pause
