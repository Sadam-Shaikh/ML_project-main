#!/bin/bash
# Build script for Auto-scraper version

echo "🚀 Starting build process for Myntra Review Analyzer (Auto Scraper)..."

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip

# Install core dependencies
echo "📦 Installing core dependencies..."
pip install streamlit==1.50.0 pandas==2.2.3 plotly==5.18.0 requests==2.32.3

# Install web scraping dependencies
echo "📦 Installing web scraping dependencies..."
pip install beautifulsoup4==4.12.2 lxml==4.9.3 html5lib==1.1

# Install optional dependencies
echo "📦 Installing optional dependencies..."
pip install python-dotenv==1.0.1 || echo "⚠️ python-dotenv failed, continuing..."

echo "✅ Build completed successfully!"
echo "🤖 Auto-scraper version ready for deployment"
