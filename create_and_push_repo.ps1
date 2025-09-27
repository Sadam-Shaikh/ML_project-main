# PowerShell script to create GitHub repository and push code
# Myntra Review Analyzer - GitHub Setup

Write-Host "🛍️ Myntra Review Analyzer - GitHub Repository Setup" -ForegroundColor Green
Write-Host "=================================================" -ForegroundColor Green

# Check if Git is available
try {
    $gitVersion = git --version
    Write-Host "✅ Git is available: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Git is not installed or not in PATH" -ForegroundColor Red
    exit 1
}

# Check current Git status
Write-Host "`n📋 Current Git Status:" -ForegroundColor Yellow
git status

Write-Host "`n🌐 Remote Configuration:" -ForegroundColor Yellow
git remote -v

Write-Host "`n📦 Repository Information:" -ForegroundColor Yellow
Write-Host "Repository Name: myntra-review-analyzer" -ForegroundColor Cyan
Write-Host "GitHub URL: https://github.com/Sadam-Shaikh/myntra-review-analyzer" -ForegroundColor Cyan
Write-Host "Local Path: $(Get-Location)" -ForegroundColor Cyan

Write-Host "`n🚀 Instructions to Complete Setup:" -ForegroundColor Yellow
Write-Host "1. Open your web browser" -ForegroundColor White
Write-Host "2. Go to: https://github.com/Sadam-Shaikh" -ForegroundColor White
Write-Host "3. Click 'New repository' or the '+' button" -ForegroundColor White
Write-Host "4. Repository name: myntra-review-analyzer" -ForegroundColor White
Write-Host "5. Description: 🛍️ Myntra Review Analyzer - Web scraping and analysis application" -ForegroundColor White
Write-Host "6. Choose Public or Private" -ForegroundColor White
Write-Host "7. ⚠️ IMPORTANT: Do NOT check 'Add a README file'" -ForegroundColor Red
Write-Host "8. ⚠️ IMPORTANT: Do NOT check 'Add .gitignore'" -ForegroundColor Red
Write-Host "9. ⚠️ IMPORTANT: Do NOT check 'Choose a license'" -ForegroundColor Red
Write-Host "10. Click 'Create repository'" -ForegroundColor White

Write-Host "`n⏳ Waiting for you to create the repository..." -ForegroundColor Yellow
Write-Host "Press any key when you have created the repository on GitHub..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

Write-Host "`n🚀 Attempting to push to GitHub..." -ForegroundColor Green

try {
    # Try to push to GitHub
    git push -u origin main
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "`n✅ SUCCESS! Code pushed to GitHub!" -ForegroundColor Green
        Write-Host "🌐 Repository URL: https://github.com/Sadam-Shaikh/myntra-review-analyzer" -ForegroundColor Cyan
        Write-Host "`n🎉 Your Myntra Review Analyzer is now on GitHub!" -ForegroundColor Green
        Write-Host "📊 Features included:" -ForegroundColor Yellow
        Write-Host "   • Web scraping from Myntra" -ForegroundColor White
        Write-Host "   • Data analysis with charts" -ForegroundColor White
        Write-Host "   • MongoDB integration" -ForegroundColor White
        Write-Host "   • Interactive Streamlit UI" -ForegroundColor White
        Write-Host "   • Product comparison" -ForegroundColor White
        Write-Host "   • Review sentiment analysis" -ForegroundColor White
    } else {
        Write-Host "`n❌ Error pushing to GitHub. Please check:" -ForegroundColor Red
        Write-Host "   1. Repository exists on GitHub" -ForegroundColor White
        Write-Host "   2. You have write access" -ForegroundColor White
        Write-Host "   3. Internet connection is working" -ForegroundColor White
        Write-Host "   4. GitHub credentials are configured" -ForegroundColor White
    }
} catch {
    Write-Host "`n❌ Error: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host "`n📝 Next Steps:" -ForegroundColor Yellow
Write-Host "1. Visit your repository: https://github.com/Sadam-Shaikh/myntra-review-analyzer" -ForegroundColor White
Write-Host "2. Verify all files are uploaded" -ForegroundColor White
Write-Host "3. Check that README.md displays properly" -ForegroundColor White
Write-Host "4. Share your repository with others!" -ForegroundColor White

Write-Host "`nPress any key to exit..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
