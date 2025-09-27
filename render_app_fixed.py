#!/usr/bin/env python3
"""
Fixed Render deployment version of Myntra Review Analyzer
This version handles different CSV formats and missing columns gracefully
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
        'Product Name': ['Nike Air Max', 'Nike Air Max', 'Adidas Ultraboost', 'Adidas Ultraboost', 'Puma RS-X'],
        'Over_All_Rating': [4.5, 4.5, 4.2, 4.2, 4.0],
        'Price': ['₹8,999', '₹8,999', '₹12,999', '₹12,999', '₹6,999'],
        'Date': ['2024-01-15', '2024-01-20', '2024-01-18', '2024-01-22', '2024-01-25'],
        'Rating': [5.0, 4.0, 4.5, 3.5, 4.0],
        'Name': ['John Doe', 'Jane Smith', 'Mike Johnson', 'Sarah Wilson', 'Alex Brown'],
        'Comment': [
            'Excellent shoes, very comfortable!',
            'Good quality, fast delivery',
            'Great running shoes, highly recommended',
            'Average quality, could be better',
            'Nice design, good value for money'
        ]
    }
    return pd.DataFrame(sample_data)

def detect_columns(data):
    """Detect available columns and suggest mappings"""
    columns = data.columns.tolist()
    
    # Common column mappings
    column_mapping = {
        'product': ['product', 'product_name', 'productname', 'item', 'name'],
        'rating': ['rating', 'score', 'stars', 'review_rating', 'user_rating'],
        'comment': ['comment', 'review', 'feedback', 'text', 'description'],
        'price': ['price', 'cost', 'amount', 'value'],
        'date': ['date', 'timestamp', 'created_at', 'review_date'],
        'user': ['user', 'name', 'username', 'reviewer', 'customer']
    }
    
    detected = {}
    for key, possible_names in column_mapping.items():
        for col in columns:
            if any(name.lower() in col.lower() for name in possible_names):
                detected[key] = col
                break
    
    return detected, columns

def display_analysis(data):
    """Display analysis charts and insights with flexible column handling"""
    st.header("📊 Analysis Results")
    
    # Detect available columns
    detected_cols, all_cols = detect_columns(data)
    
    # Show detected columns
    st.subheader("🔍 Detected Columns")
    col_info = st.columns(2)
    with col_info[0]:
        st.write("**Available Columns:**")
        for col in all_cols:
            st.write(f"• {col}")
    
    with col_info[1]:
        st.write("**Detected Mappings:**")
        for key, col in detected_cols.items():
            st.write(f"• {key.title()}: {col}")
    
    # Basic statistics
    st.subheader("📈 Basic Statistics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Reviews", len(data))
    
    with col2:
        if 'product' in detected_cols:
            unique_products = data[detected_cols['product']].nunique()
            st.metric("Unique Products", unique_products)
        else:
            st.metric("Unique Products", "N/A")
    
    with col3:
        if 'rating' in detected_cols:
            try:
                rating_col = detected_cols['rating']
                numeric_ratings = pd.to_numeric(data[rating_col], errors='coerce')
                avg_rating = numeric_ratings.mean()
                st.metric("Average Rating", f"{avg_rating:.2f}")
            except:
                st.metric("Average Rating", "N/A")
        else:
            st.metric("Average Rating", "N/A")
    
    with col4:
        if 'date' in detected_cols:
            try:
                date_col = detected_cols['date']
                date_range = f"{data[date_col].min()} to {data[date_col].max()}"
                st.metric("Date Range", date_range[:20] + "..." if len(date_range) > 20 else date_range)
            except:
                st.metric("Date Range", "N/A")
        else:
            st.metric("Date Range", "N/A")
    
    # Product analysis (if product column exists)
    if 'product' in detected_cols:
        st.subheader("🏆 Product Analysis")
        product_col = detected_cols['product']
        
        # Product counts
        product_counts = data[product_col].value_counts()
        st.write("**Product Review Counts:**")
        st.bar_chart(product_counts)
        
        # Product comparison table
        if 'rating' in detected_cols:
            try:
                rating_col = detected_cols['rating']
                numeric_ratings = pd.to_numeric(data[rating_col], errors='coerce')
                product_stats = data.groupby(product_col).agg({
                    rating_col: ['mean', 'count']
                }).round(2)
                st.write("**Product Rating Statistics:**")
                st.dataframe(product_stats, width='stretch')
            except:
                st.info("Could not generate product statistics due to rating format issues.")
    
    # Rating distribution (if rating column exists)
    if 'rating' in detected_cols:
        st.subheader("⭐ Rating Distribution")
        try:
            rating_col = detected_cols['rating']
            numeric_ratings = pd.to_numeric(data[rating_col], errors='coerce')
            rating_counts = numeric_ratings.value_counts().sort_index()
            st.bar_chart(rating_counts)
        except:
            st.info("Could not generate rating distribution due to rating format issues.")
    
    # Top reviews (if comment column exists)
    if 'comment' in detected_cols:
        st.subheader("💬 Sample Reviews")
        comment_col = detected_cols['comment']
        
        # Show sample reviews
        sample_reviews = data.head(5)
        for idx, row in sample_reviews.iterrows():
            product_name = row[detected_cols.get('product', 'Unknown')] if 'product' in detected_cols else "Unknown Product"
            comment = str(row[comment_col])[:100] + "..." if len(str(row[comment_col])) > 100 else str(row[comment_col])
            
            st.write(f"**{product_name}**")
            st.write(f"*{comment}*")
            st.write("---")
    
    # Data quality check
    st.subheader("🔍 Data Quality Check")
    quality_info = st.columns(3)
    
    with quality_info[0]:
        missing_data = data.isnull().sum().sum()
        st.metric("Missing Values", missing_data)
    
    with quality_info[1]:
        duplicate_rows = data.duplicated().sum()
        st.metric("Duplicate Rows", duplicate_rows)
    
    with quality_info[2]:
        st.metric("Data Completeness", f"{((len(data) * len(data.columns) - missing_data) / (len(data) * len(data.columns)) * 100):.1f}%")

def main():
    st.title("🛍️ Myntra Review Analyzer")
    st.markdown("---")
    
    # Add deployment info
    st.sidebar.info("🌐 **Deployed on Render**")
    st.sidebar.info("📊 **Version**: 1.1.0 (Fixed)")
    st.sidebar.info("🔧 **Mode**: Flexible CSV Analysis")
    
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
    st.markdown("This is a flexible version that can handle different CSV formats. Here's some sample data:")
    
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
    st.markdown("Upload your own review data in CSV format. The app will automatically detect columns.")
    
    # Show expected format
    with st.expander("📋 Expected CSV Format (any of these columns will work)"):
        st.write("**Required:** At least one of these columns:")
        st.write("• Product information: 'product', 'product_name', 'name', 'item'")
        st.write("• Reviews: 'comment', 'review', 'feedback', 'text'")
        st.write("• Ratings: 'rating', 'score', 'stars' (numeric values)")
        st.write("• Optional: 'price', 'date', 'user', 'customer'")
    
    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
    
    if uploaded_file is not None:
        try:
            data = pd.read_csv(uploaded_file)
            st.session_state["data"] = data
            st.session_state["product_name"] = "Uploaded Data"
            
            st.success("✅ Data uploaded successfully!")
            
            # Show column detection
            detected_cols, all_cols = detect_columns(data)
            st.info(f"🔍 Detected {len(detected_cols)} relevant columns from {len(all_cols)} total columns")
            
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
