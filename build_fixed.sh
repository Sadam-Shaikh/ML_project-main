#!/bin/bash
# Fixed build script for Render deployment

echo "🚀 Starting build process for Myntra Review Analyzer (Fixed Version)..."

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip

# Install core dependencies only
echo "📦 Installing core dependencies..."
pip install streamlit==1.50.0 pandas==2.2.3 plotly==5.18.0 requests==2.32.3 python-dotenv==1.0.1

# Try to install optional dependencies (non-critical)
echo "📦 Installing optional dependencies..."
pip install beautifulsoup4==4.12.2 || echo "⚠️ BeautifulSoup4 failed, continuing..."
pip install pymongo==4.2.0 || echo "⚠️ PyMongo failed, continuing..."

echo "✅ Build completed successfully!"
echo "🎯 Using fixed app version with flexible CSV handling"
