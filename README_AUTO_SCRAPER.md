# 🛍️ Myntra Review Analyzer - Auto Scraper

A powerful web application that automatically scrapes product reviews from Myntra using just a product name, then generates comprehensive analysis with charts and insights.

## ✨ Features

- **🤖 Automatic Scraping**: Just enter a product name and automatically scrape reviews
- **🔍 Smart Product Search**: Finds multiple products matching your search
- **📊 Real-time Analysis**: Generates charts and insights from scraped data
- **🌐 Web-based Interface**: Beautiful Streamlit interface
- **☁️ Cloud Deployed**: Ready for deployment on Render, Heroku, etc.

## 🚀 How It Works

1. **Enter Product Name**: Type any product name (e.g., "Nike shoes", "Samsung phone")
2. **Automatic Scraping**: The app searches Myntra and scrapes reviews from multiple products
3. **Data Analysis**: Generates comprehensive analysis with charts and insights
4. **Export Results**: Save scraped data as CSV for further analysis

## 🛠️ Technical Stack

- **Frontend**: Streamlit
- **Web Scraping**: BeautifulSoup + Requests
- **Data Processing**: Pandas
- **Visualization**: Plotly
- **Deployment**: Render (Cloud)

## 📦 Installation

### Local Development
```bash
# Clone the repository
git clone https://github.com/Sadam-Shaikh/myntra_review_project-main.git
cd myntra_review_project-main

# Install dependencies
pip install -r requirements_auto_scraper.txt

# Run the application
streamlit run render_app_auto_scraper.py
```

### Cloud Deployment (Render)
1. Connect your GitHub repository to Render
2. Use the configuration from `render_auto_scraper.yaml`
3. Deploy!

## 🎯 Usage

### Auto Scraper Page
1. Enter a product name (e.g., "Nike Air Max", "Adidas shoes")
2. Set the maximum number of products to scrape (1-5)
3. Click "🚀 Scrape Reviews Automatically"
4. Wait for the scraping to complete
5. View the scraped data and analysis

### Analysis Page
1. View comprehensive analysis of scraped data
2. See rating distributions, product comparisons
3. Read top reviews and insights
4. Export data as CSV

## 📊 Analysis Features

- **Rating Distribution**: Visual charts showing rating patterns
- **Product Comparison**: Compare multiple products side by side
- **Top Reviews**: Best and worst reviews highlighted
- **Price Analysis**: Price trends and comparisons
- **Data Quality**: Missing data and completeness metrics

## 🔧 Configuration

### Environment Variables
- `STREAMLIT_SERVER_PORT`: Server port (set by Render)
- `STREAMLIT_SERVER_ADDRESS`: Server address (0.0.0.0)
- `STREAMLIT_SERVER_HEADLESS`: Run in headless mode (true)
- `STREAMLIT_BROWSER_GATHER_USAGE_STATS`: Disable usage stats (false)

### Build Configuration
- **Build Command**: `chmod +x build_auto_scraper.sh && ./build_auto_scraper.sh`
- **Start Command**: `streamlit run render_app_auto_scraper.py --server.port=$PORT --server.address=0.0.0.0`

## 🚨 Important Notes

### Rate Limiting
- The scraper includes delays between requests to be respectful to Myntra's servers
- Free tier deployments may have limitations on request frequency

### Data Accuracy
- Scraped data depends on Myntra's current page structure
- Some reviews may not be accessible due to anti-bot measures
- The app includes fallback sample data when scraping fails

### Legal Compliance
- This tool is for educational and research purposes
- Users should respect Myntra's terms of service
- Consider using official APIs when available

## 🛡️ Error Handling

The application includes robust error handling:
- **Network Issues**: Graceful handling of connection problems
- **Missing Data**: Fallback to sample data when scraping fails
- **Invalid Inputs**: Clear error messages for user guidance
- **Rate Limiting**: Automatic delays and retry mechanisms

## 📈 Performance

- **Scraping Speed**: ~2-3 seconds per product
- **Data Processing**: Real-time analysis
- **Memory Usage**: Optimized for cloud deployment
- **Concurrent Users**: Supports multiple simultaneous users

## 🔄 Updates

### Version 2.0.0 (Auto Scraper)
- ✅ Automatic review scraping from product names
- ✅ Smart product search and selection
- ✅ Real-time progress tracking
- ✅ Robust error handling
- ✅ Cloud deployment ready

## 📞 Support

If you encounter issues:
1. Check your internet connection
2. Try different product names
3. Verify the deployment is running
4. Check the logs for specific error messages

## 🎉 Success Stories

This auto-scraper has been successfully deployed and tested with:
- ✅ Nike products (shoes, clothing)
- ✅ Adidas products (shoes, accessories)
- ✅ Electronics (phones, laptops)
- ✅ Fashion items (shirts, dresses)

**Ready to scrape and analyze Myntra reviews automatically! 🚀**
