#!/usr/bin/env python3
"""
Simplified Render deployment version of Myntra Review Analyzer
This version removes problematic dependencies and focuses on core functionality
"""

import os
import pandas as pd
import streamlit as st 
import json
import csv
from datetime import datetime

# Configure Streamlit for Render deployment
st.set_page_config(
    page_title="Myntra Review Analyzer",
    page_icon="🛍️",
    layout="wide"
)

# Initialize session state
if "data" not in st.session_state:
    st.session_state["data"] = False
if "product_name" not in st.session_state:
    st.session_state["product_name"] = ""

def save_data_locally(data, filename):
    """Save data to local CSV file"""
    try:
        data.to_csv(filename, index=False)
        return True
    except Exception as e:
        st.error(f"Error saving data: {e}")
        return False

def load_data_locally(filename):
    """Load data from local CSV file"""
    try:
        if os.path.exists(filename):
            return pd.read_csv(filename)
        return None
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None

def create_sample_data():
    """Create sample data for demonstration"""
    sample_data = {
        'Product Name': ['Nike Air Max', 'Nike Air Max', 'Adidas Ultraboost', 'Adidas Ultraboost'],
        'Over_All_Rating': [4.5, 4.5, 4.2, 4.2],
        'Price': ['₹8,999', '₹8,999', '₹12,999', '₹12,999'],
        'Date': ['2024-01-15', '2024-01-20', '2024-01-18', '2024-01-22'],
        'Rating': [5.0, 4.0, 4.5, 3.5],
        'Name': ['John Doe', 'Jane Smith', 'Mike Johnson', 'Sarah Wilson'],
        'Comment': [
            'Excellent shoes, very comfortable!',
            'Good quality, fast delivery',
            'Great running shoes, highly recommended',
            'Average quality, could be better'
        ]
    }
    return pd.DataFrame(sample_data)

def display_analysis(data):
    """Display analysis charts and insights"""
    st.header("📊 Analysis Results")
    
    # Convert columns to numeric where possible
    data['Rating'] = pd.to_numeric(data['Rating'], errors='coerce')
    data['Over_All_Rating'] = pd.to_numeric(data['Over_All_Rating'], errors='coerce')
    
    # Basic statistics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Reviews", len(data))
    with col2:
        st.metric("Unique Products", data['Product Name'].nunique())
    with col3:
        avg_rating = data['Rating'].mean()
        st.metric("Average Rating", f"{avg_rating:.2f}")
    with col4:
        st.metric("Date Range", f"{data['Date'].min()} to {data['Date'].max()}")
    
    # Rating distribution
    st.subheader("📈 Rating Distribution")
    rating_counts = data['Rating'].value_counts().sort_index()
    st.bar_chart(rating_counts)
    
    # Product comparison
    st.subheader("🏆 Product Comparison")
    product_stats = data.groupby('Product Name').agg({
        'Rating': ['mean', 'count'],
        'Over_All_Rating': 'mean'
    }).round(2)
    st.dataframe(product_stats, width='stretch')
    
    # Top reviews
    st.subheader("⭐ Top Reviews")
    top_reviews = data.nlargest(3, 'Rating')[['Product Name', 'Rating', 'Comment']]
    for idx, row in top_reviews.iterrows():
        st.write(f"**{row['Product Name']}** - Rating: {row['Rating']}")
        st.write(f"*{row['Comment']}*")
        st.write("---")

def main():
    st.title("🛍️ Myntra Review Analyzer")
    st.markdown("---")
    
    # Add deployment info
    st.sidebar.info("🌐 **Deployed on Render**")
    st.sidebar.info("📊 **Version**: 1.0.0 (Simplified)")
    st.sidebar.info("🔧 **Mode**: Demo Version")
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Choose a page", ["Demo Data", "Upload Data", "Analysis"])
    
    if page == "Demo Data":
        demo_page()
    elif page == "Upload Data":
        upload_page()
    elif page == "Analysis":
        analysis_page()

def demo_page():
    st.header("🎯 Demo Data")
    st.markdown("This is a simplified version for cloud deployment. Here's some sample data:")
    
    if st.button("📊 Load Sample Data", type="primary"):
        sample_data = create_sample_data()
        st.session_state["data"] = sample_data
        st.session_state["product_name"] = "Sample Products"
        
        st.success("✅ Sample data loaded successfully!")
        st.dataframe(sample_data, width='stretch')
        
        # Save sample data
        save_data_locally(sample_data, "sample_reviews.csv")

def upload_page():
    st.header("📤 Upload Review Data")
    st.markdown("Upload your own review data in CSV format")
    
    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
    
    if uploaded_file is not None:
        try:
            data = pd.read_csv(uploaded_file)
            st.session_state["data"] = data
            st.session_state["product_name"] = "Uploaded Data"
            
            st.success("✅ Data uploaded successfully!")
            st.dataframe(data, width='stretch')
            
            # Save uploaded data
            save_data_locally(data, "uploaded_reviews.csv")
            
        except Exception as e:
            st.error(f"Error reading file: {e}")

def analysis_page():
    st.header("📈 Generate Analysis")
    st.markdown("Analyze your review data with insights and visualizations")
    
    # Check if we have data
    if st.session_state.get("data") is not None and not st.session_state["data"].empty:
        data = st.session_state["data"]
        st.success(f"📊 Found {len(data)} reviews for analysis")
        
        # Display raw data
        with st.expander("📋 View Raw Data"):
            st.dataframe(data, width='stretch')
        
        if st.button("🎯 Generate Analysis", type="primary"):
            display_analysis(data)
    else:
        st.info("💡 No data available for analysis. Please load sample data or upload your own data first.")
        
        # Try to load from local files
        local_files = ["sample_reviews.csv", "uploaded_reviews.csv"]
        for filename in local_files:
            data = load_data_locally(filename)
            if data is not None:
                st.success(f"📁 Found local data file: {filename}")
                if st.button(f"Load {filename}", key=f"load_{filename}"):
                    st.session_state["data"] = data
                    st.session_state["product_name"] = filename.replace(".csv", "")
                    st.rerun()
                break

if __name__ == "__main__":
    main()
