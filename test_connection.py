#!/usr/bin/env python3
"""
Test script to verify the Myntra Review Analyzer is running
"""

import requests
import time

def test_connection():
    """Test if the application is accessible"""
    urls_to_try = [
        "http://localhost:8501",
        "http://127.0.0.1:8501",
        "http://10.154.31.207:8501"
    ]
    
    print("🛍️ Testing Myntra Review Analyzer Connection...")
    print("=" * 50)
    
    for url in urls_to_try:
        try:
            print(f"🔍 Testing {url}...")
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                print(f"✅ SUCCESS! Application is running at: {url}")
                print(f"📊 Status Code: {response.status_code}")
                print(f"🌐 You can access your app at: {url}")
                return True
            else:
                print(f"⚠️  Got status code: {response.status_code}")
        except requests.exceptions.ConnectionError:
            print(f"❌ Connection failed for {url}")
        except requests.exceptions.Timeout:
            print(f"⏰ Timeout for {url}")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print("\n❌ Could not connect to the application")
    print("💡 Try these solutions:")
    print("1. Make sure the app is running: python -m streamlit run app.py")
    print("2. Check if port 8501 is blocked by firewall")
    print("3. Try running as administrator")
    return False

if __name__ == "__main__":
    test_connection()
