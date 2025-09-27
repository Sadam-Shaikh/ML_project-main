<<<<<<< HEAD
# Myntra Review Analyzer

A web application that scrapes product reviews from Myntra, analyzes them, and generates insights with visualizations. The app allows users to search for products, select multiple items for analysis, and compare them based on customer reviews.

## Features

- **Product Search**: Search for products on Myntra by name or category
- **Review Scraping**: Collect customer reviews for selected products
- **Sentiment Analysis**: Analyze the sentiment of reviews (positive, negative, neutral)
- **Topic Extraction**: Identify common topics mentioned in reviews
- **Rating Analysis**: Analyze rating distributions and averages
- **Visualizations**: Generate interactive charts and graphs for better insights
- **Product Comparison**: Compare multiple products based on reviews and ratings

## Tech Stack

- **Backend**: Python, Flask
- **Web Scraping**: Requests, BeautifulSoup4
- **Data Analysis**: Pandas, NumPy, NLTK, Scikit-learn
- **Visualization**: Plotly, Matplotlib, Seaborn
- **Frontend**: HTML, CSS, Bootstrap, JavaScript

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/myntra-review-analyzer.git
   cd myntra-review-analyzer
   ```

2. Create and activate a virtual environment (optional but recommended):
   ```bash
   # On Windows
   python -m venv .venv
   .venv\Scripts\activate

   # On macOS/Linux
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install the required dependencies:
=======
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
>>>>>>> 40c0eb7dddb19cbcb55e49d0ed04ea4cff3cb537
   ```bash
   pip install -r requirements.txt
   ```

<<<<<<< HEAD
## Usage

### Running Locally

1. Start the Flask application:
   ```bash
   cd src
   python app.py
   ```
   or use the simplified version for testing:
   ```bash
   cd src
   python app_simple.py
   ```

2. Open your web browser and navigate to:
   ```
   http://localhost:5000
   ```

3. Use the application:
   - Enter a product name or category in the search box
   - Select one or more products from the search results
   - Set the maximum number of reviews to analyze per product
   - Click "Analyze Selected Products"
   - View the analysis results and visualizations

### API Usage

The application also provides API endpoints for programmatic access:

1. Search for products:
   ```
   GET /api/products/search?query=<search_term>
   ```

2. Analyze products:
   ```
   POST /api/products/analyze
   Content-Type: application/json
   
   {
     "product_urls": ["https://www.myntra.com/product1", "https://www.myntra.com/product2"],
     "max_reviews": 50
   }
   ```

## Deployment

### Deploying to Render

1. Create a new Web Service on Render
2. Connect your GitHub repository
3. Use the following settings:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `cd src && gunicorn app:app`
   - Python Version: 3.9 (or your preferred version)

Alternatively, you can use the provided `render.yaml` file for deployment:

```bash
render blueprint apply
```

## Project Structure

```
├── config/                 # Configuration files
├── data/                   # Data storage
│   └── raw/                # Raw scraped data
├── src/                    # Source code
│   ├── components/         # Application components
│   │   ├── scraper.py      # Web scraping module
│   │   └── analyzer.py     # Data analysis module
│   ├── templates/          # HTML templates
│   │   ├── index.html      # Home page
│   │   ├── search_results.html  # Search results page
│   │   ├── results.html    # Analysis results page
│   │   └── error.html      # Error page
│   ├── static/             # Static files (CSS, JS, images)
│   │   ├── images/         # Generated visualizations
│   │   └── data/           # Processed data files
│   ├── app.py              # Main Flask application
│   └── app_simple.py       # Simplified version for testing
├── requirements.txt        # Python dependencies
├── Procfile               # Deployment configuration for Heroku
├── render.yaml            # Deployment configuration for Render
└── README.md              # Project documentation
```

## Limitations

- The web scraper is designed for educational purposes and should be used responsibly
- Myntra's website structure may change, which could affect the scraper's functionality
- The application respects rate limits and adds delays between requests to avoid overloading the server
- For large-scale analysis, consider using official APIs if available

## Future Improvements

- Add user authentication and saved analyses
- Implement caching to reduce redundant scraping
- Add more advanced NLP features (aspect-based sentiment analysis, etc.)
- Improve error handling and retry mechanisms
- Add support for more e-commerce platforms

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgements

- [Flask](https://flask.palletsprojects.com/) - Web framework
- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/) - Web scraping library
- [NLTK](https://www.nltk.org/) - Natural language processing
- [Plotly](https://plotly.com/) - Interactive visualizations
- [Bootstrap](https://getbootstrap.com/) - Frontend framework
=======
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
>>>>>>> 40c0eb7dddb19cbcb55e49d0ed04ea4cff3cb537
