# Myntra Product Scraper and Review Analyzer

## Overview

This application allows you to search for products on Myntra, scrape their details, and analyze their reviews. Due to potential limitations with Myntra's API and web scraping restrictions, this version uses a combination of real scraping and synthetic data generation to demonstrate the functionality.

## Features

1. **Product Search**: Search for products on Myntra by keyword
2. **Product Details**: View product information including name, brand, price, and rating
3. **Review Analysis**: Generate and analyze product reviews with sentiment analysis
4. **Visual Results**: View charts and statistics about product reviews

## How to Use

### Running the Application

You have two options to run the application:

#### Option 1: Using the simplified version (recommended)

This version doesn't require all dependencies and works reliably:

```
python simple_myntra_app.py
```

Then open your browser to http://127.0.0.1:5000

#### Option 2: Using the full version

This requires all dependencies to be installed:

```
python run_app.py
```

Or on Windows:

```
run_app.bat
```

### Using the Application

1. Enter a product search term in the search box (e.g., "shoes", "shirts", "watches")
2. Select the products you want to analyze from the search results
3. Click "Analyze Selected Products" to see the review analysis

## Technical Details

### Simplified Version (simple_myntra_app.py)

The simplified version uses a combination of:

- Real web scraping for product search (when possible)
- Synthetic data generation for product details and reviews

This approach ensures the application works even when Myntra's website changes or blocks scraping attempts.

### Full Version (app.py)

The full version attempts to scrape real data from Myntra but may encounter limitations:

- Myntra might block repeated scraping attempts
- The website structure might change, breaking the scraper
- API endpoints might require authentication

## Troubleshooting

### Connection Issues

If you encounter "Connection Refused" errors:

1. Make sure you're using the correct host (127.0.0.1 instead of localhost)
2. Check that no other application is using port 5000
3. Try running the simplified version instead

### Scraping Issues

If the application isn't scraping products or generating reviews:

1. Use the simplified version (simple_myntra_app.py) which generates synthetic data
2. Check your internet connection
3. Myntra might be blocking scraping attempts - try again later

## Dependencies

The simplified version requires:

- Flask
- Requests
- BeautifulSoup4

The full version additionally requires:

- NLTK
- Pandas
- Matplotlib
- Seaborn

## Disclaimer

This application is for educational purposes only. Web scraping may violate Myntra's terms of service. Use responsibly and consider Myntra's robots.txt and terms of service.