#!/usr/bin/env python3
"""
Test script for Myntra Review Analyzer
This script tests the core functionality without starting the web server
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    print("🧪 Testing imports...")
    
    try:
        import pandas as pd
        print("✅ pandas imported successfully")
    except ImportError as e:
        print(f"❌ pandas import failed: {e}")
        return False
    
    try:
        import streamlit as st
        print("✅ streamlit imported successfully")
    except ImportError as e:
        print(f"❌ streamlit import failed: {e}")
        return False
    
    try:
        import plotly.express as px
        print("✅ plotly imported successfully")
    except ImportError as e:
        print(f"❌ plotly import failed: {e}")
        return False
    
    try:
        from selenium import webdriver
        print("✅ selenium imported successfully")
    except ImportError as e:
        print(f"❌ selenium import failed: {e}")
        return False
    
    try:
        from bs4 import BeautifulSoup
        print("✅ beautifulsoup imported successfully")
    except ImportError as e:
        print(f"❌ beautifulsoup import failed: {e}")
        return False
    
    return True

def test_project_structure():
    """Test if all required files exist"""
    print("\n🔍 Testing project structure...")
    
    required_files = [
        "app.py",
        "requirements.txt",
        "src/cloud_io/__init__.py",
        "src/constants/__init__.py",
        "src/scrapper/scrape.py",
        "src/data_report/generate_data_report.py",
        "src/utils/__init__.py",
        "src/exception.py"
    ]
    
    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING")
            missing_files.append(file)
    
    return len(missing_files) == 0

def test_core_modules():
    """Test if core modules can be imported"""
    print("\n🔧 Testing core modules...")
    
    try:
        from src.cloud_io import MongoIO
        print("✅ MongoIO imported successfully")
    except ImportError as e:
        print(f"❌ MongoIO import failed: {e}")
        return False
    
    try:
        from src.constants import SESSION_PRODUCT_KEY
        print("✅ Constants imported successfully")
    except ImportError as e:
        print(f"❌ Constants import failed: {e}")
        return False
    
    try:
        from src.scrapper.scrape import ScrapeReviews
        print("✅ ScrapeReviews imported successfully")
    except ImportError as e:
        print(f"❌ ScrapeReviews import failed: {e}")
        return False
    
    try:
        from src.data_report.generate_data_report import DashboardGenerator
        print("✅ DashboardGenerator imported successfully")
    except ImportError as e:
        print(f"❌ DashboardGenerator import failed: {e}")
        return False
    
    return True

def main():
    """Main test function"""
    print("🛍️ Myntra Review Analyzer - Test Suite")
    print("=" * 50)
    
    # Test imports
    if not test_imports():
        print("\n❌ Import test failed. Please install missing dependencies.")
        print("Run: pip install -r requirements.txt")
        sys.exit(1)
    
    # Test project structure
    if not test_project_structure():
        print("\n❌ Project structure test failed. Some files are missing.")
        sys.exit(1)
    
    # Test core modules
    if not test_core_modules():
        print("\n❌ Core modules test failed. Check the source code.")
        sys.exit(1)
    
    print("\n🎉 All tests passed! The application is ready to run.")
    print("\nTo start the application:")
    print("1. Run: python run_app.py")
    print("2. Or double-click: run_app.bat (Windows)")
    print("3. Or manually: streamlit run app.py")

if __name__ == "__main__":
    main()
