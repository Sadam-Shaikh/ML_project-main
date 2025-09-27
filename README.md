# 🛍️ Myntra Review Analyzer

A comprehensive web application for scraping and analyzing product reviews from Myntra. This tool allows you to search for products, scrape their reviews, and generate detailed analysis with visualizations.

## ✨ Features

- **🔍 Product Search & Scraping**: Search for any product on Myntra and scrape reviews
- **📊 Data Analysis**: Generate comprehensive analysis with charts and insights
- **📈 Visualizations**: Interactive charts showing ratings, prices, and sentiment
- **☁️ Cloud Storage**: Store scraped data in MongoDB for future analysis
- **🎯 Multi-Product Support**: Analyze multiple products simultaneously

## 🚀 Quick Start

### Option 1: Using the Batch File (Windows)
1. Double-click `run_app.bat`
2. The application will automatically install dependencies and start

### Option 2: Using Python Script
```bash
python run_app.py
```

### Option 3: Manual Start
```bash
# Install dependencies
pip install -r requirements.txt

# Start the application
streamlit run app.py
```

## 📋 Prerequisites

- Python 3.7 or higher
- Chrome browser (for web scraping)
- Internet connection

## 🛠️ Installation

1. **Clone or download** this project
2. **Navigate** to the project directory
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 📖 How to Use

### Step 1: Search & Scrape Reviews
1. Open the application (it will open in your browser at `http://localhost:8501`)
2. Go to the "Search & Scrape" page
3. Enter a product name (e.g., "Nike shoes", "Adidas t-shirt")
4. Set the number of products to analyze (1-10)
5. Click "🚀 Scrape Reviews"
6. Wait for the scraping to complete (may take a few minutes)

### Step 2: Generate Analysis
1. Go to the "Generate Analysis" page
2. Click "🎯 Generate Comprehensive Analysis"
3. View detailed insights including:
   - Average ratings by product
   - Price comparisons
   - Positive and negative reviews
   - Rating distributions
   - Interactive charts

## 📊 Analysis Features

The analysis includes:

- **📈 General Information**:
  - Average ratings pie chart
  - Price comparison bar chart
  - Overall statistics

- **🎯 Product-Specific Analysis**:
  - Average price and rating for each product
  - Top positive reviews (4.5+ stars)
  - Top negative reviews (2 stars or less)
  - Rating count distribution

## 🔧 Technical Details

### Dependencies
- **Streamlit**: Web application framework
- **Pandas**: Data manipulation
- **Plotly**: Interactive visualizations
- **Selenium**: Web scraping
- **BeautifulSoup**: HTML parsing
- **MongoDB**: Data storage

### Project Structure
```
myntra_review_project/
├── app.py                          # Main application
├── run_app.py                      # Python runner script
├── run_app.bat                     # Windows batch runner
├── requirements.txt                # Dependencies
├── src/
│   ├── cloud_io/                   # MongoDB operations
│   ├── constants/                  # Configuration
│   ├── data_report/                # Analysis generation
│   ├── scrapper/                   # Web scraping logic
│   └── utils/                      # Utility functions
└── templates/                      # HTML templates
```

## 🚨 Troubleshooting

### Common Issues:

1. **Chrome browser not found**:
   - Make sure Chrome is installed
   - The app uses Chrome for web scraping

2. **Scraping fails**:
   - Check your internet connection
   - Try with a different product name
   - Some products may not have reviews

3. **Dependencies issues**:
   - Run `pip install -r requirements.txt`
   - Make sure you're using Python 3.7+

4. **MongoDB connection issues**:
   - The app uses a cloud MongoDB instance
   - Check your internet connection

## 📝 Example Usage

1. **Search for "Nike shoes"** → Get 3 products with reviews
2. **Analyze the data** → See ratings, prices, and sentiment
3. **Compare products** → Visual charts showing differences
4. **Read reviews** → See what customers are saying

## 🤝 Contributing

Feel free to contribute to this project by:
- Reporting bugs
- Suggesting new features
- Improving the code
- Adding new analysis features

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

If you encounter any issues:
1. Check the troubleshooting section
2. Make sure all dependencies are installed
3. Verify your internet connection
4. Try with different product names

---

**Happy Analyzing! 🎉**