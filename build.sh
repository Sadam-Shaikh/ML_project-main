#!/bin/bash
# Build script for Render deployment

echo "🚀 Starting build process for Myntra Review Analyzer..."

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip

# Install dependencies with fallback
echo "📦 Installing core dependencies..."
pip install streamlit==1.50.0 pandas==2.2.3 plotly==5.18.0 requests==2.32.3 python-dotenv==1.0.1

# Try to install optional dependencies
echo "📦 Installing optional dependencies..."
pip install beautifulsoup4==4.12.2 pymongo==4.2.0 || echo "⚠️ Optional dependencies failed, continuing..."

# Skip problematic dependencies
echo "⚠️ Skipping problematic dependencies (tiktoken, selenium, database-connect)"

echo "✅ Build completed successfully!"
