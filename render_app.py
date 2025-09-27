#!/usr/bin/env python3
"""
Render deployment version of Myntra Review Analyzer
This version is optimized for cloud deployment on Render
"""

import os
import pandas as pd
import streamlit as st 
from src.cloud_io.simple_mongo import SimpleMongoIO
from src.constants import SESSION_PRODUCT_KEY
from src.scrapper.scrape import ScrapeReviews
from src.data_report.generate_data_report import DashboardGenerator

# Configure Streamlit for Render deployment
st.set_page_config(
    page_title="Myntra Review Analyzer",
    page_icon="🛍️",
    layout="wide"
)

# Set Streamlit configuration for cloud deployment
if 'STREAMLIT_SERVER_PORT' in os.environ:
    port = os.environ['STREAMLIT_SERVER_PORT']
else:
    port = 8501

# Initialize session state
if "data" not in st.session_state:
    st.session_state["data"] = False
if SESSION_PRODUCT_KEY not in st.session_state:
    st.session_state[SESSION_PRODUCT_KEY] = ""

def main():
    st.title("🛍️ Myntra Review Analyzer")
    st.markdown("---")
    
    # Add deployment info
    st.sidebar.info("🌐 **Deployed on Render**")
    st.sidebar.info("📊 **Version**: 1.0.0")
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Choose a page", ["Search & Scrape", "Generate Analysis"])
    
    if page == "Search & Scrape":
        scrape_page()
    elif page == "Generate Analysis":
        analysis_page()

def scrape_page():
    st.header("🔍 Search and Scrape Reviews")
    st.markdown("Enter a product name to search and scrape reviews from Myntra")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        product = st.text_input("Search Products", placeholder="e.g., Nike shoes, Adidas t-shirt")
        st.session_state[SESSION_PRODUCT_KEY] = product
    
    with col2:
        no_of_products = st.number_input("No of products to search",
                                       step=1,
                                       min_value=1,
                                       max_value=5,  # Reduced for cloud deployment
                                       value=2)
    
    if st.button("🚀 Scrape Reviews", type="primary"):
        if not product:
            st.error("Please enter a product name")
            return
            
        with st.spinner("Scraping reviews... This may take a few minutes"):
            try:
                scrapper = ScrapeReviews(
                    product_name=product,
                    no_of_products=int(no_of_products)
                )

                scrapped_data = scrapper.get_review_data()
                if scrapped_data is not None and not scrapped_data.empty:
                    st.session_state["data"] = True
                    mongoio = SimpleMongoIO()
                    mongoio.store_reviews(product_name=product,
                                        reviews=scrapped_data)
                    st.success(f"✅ Successfully scraped {len(scrapped_data)} reviews!")
                    
                    # Display the scraped data
                    st.subheader("📊 Scraped Data Preview")
                    st.dataframe(scrapped_data, width='stretch')
                    
                    # Show basic stats
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Total Reviews", len(scrapped_data))
                    with col2:
                        st.metric("Unique Products", scrapped_data['Product Name'].nunique())
                    with col3:
                        avg_rating = pd.to_numeric(scrapped_data['Rating'], errors='coerce').mean()
                        st.metric("Average Rating", f"{avg_rating:.2f}")
                        
                else:
                    st.error("No reviews found for this product. Try a different search term.")
                    
            except Exception as e:
                st.error(f"Error occurred: {str(e)}")
                st.info("Make sure you have Chrome browser installed and try again.")

def analysis_page():
    st.header("📈 Generate Analysis")
    st.markdown("Analyze scraped review data with detailed insights and visualizations")
    
    try:
        if st.session_state.get("data", False) and st.session_state.get(SESSION_PRODUCT_KEY):
            # Get data from MongoDB
            mongo_con = SimpleMongoIO()
            data = mongo_con.get_reviews(product_name=st.session_state[SESSION_PRODUCT_KEY])
            
            if data is not None and not data.empty:
                st.success(f"📊 Found {len(data)} reviews for analysis")
                
                # Display raw data
                with st.expander("📋 View Raw Data"):
                    st.dataframe(data, width='stretch')
                
                if st.button("🎯 Generate Comprehensive Analysis", type="primary"):
                    with st.spinner("Generating analysis..."):
                        dashboard = DashboardGenerator(data)
                        
                        # Display general information
                        dashboard.display_general_info()
                        
                        # Display product-specific sections
                        dashboard.display_product_sections()
            else:
                st.warning("No data available for analysis. Please scrape some reviews first.")
        else:
            st.info("💡 No data available for analysis. Please go to 'Search & Scrape' page first to collect some reviews.")
            
            # Show available products from cloud
            try:
                mongo_con = SimpleMongoIO()
                available_products = mongo_con.get_available_products()
                if available_products:
                    st.subheader("📦 Available Products in Database")
                    for product in available_products:
                        if st.button(f"Analyze {product}", key=f"analyze_{product}"):
                            st.session_state[SESSION_PRODUCT_KEY] = product
                            st.session_state["data"] = True
                            st.rerun()
            except:
                pass
                
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")

if __name__ == "__main__":
    main()
