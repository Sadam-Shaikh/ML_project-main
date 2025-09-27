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
   ```bash
   pip install -r requirements.txt
   ```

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