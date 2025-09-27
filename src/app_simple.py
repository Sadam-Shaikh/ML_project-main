import os
import pandas as pd
from flask import Flask, render_template, request, jsonify, redirect, url_for
from components.scraper import MyntraScraper
from components.analyzer import ReviewAnalyzer
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create Flask app
app = Flask(__name__)

# Create static directories if they don't exist
os.makedirs('static/images', exist_ok=True)
os.makedirs('static/data', exist_ok=True)

# Initialize scraper and analyzer
scraper = MyntraScraper()
analyzer = ReviewAnalyzer()

@app.route('/')
def index():
    """Render the home page"""
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search_products():
    """Search for products on Myntra"""
    query = request.form.get('query', '')
    
    if not query:
        return jsonify({'error': 'No search query provided'}), 400
    
    # Search for products
    products = scraper.search_product(query)
    
    return render_template('search_results.html', products=products, query=query)

@app.route('/analyze', methods=['POST'])
def analyze_products():
    """Analyze selected products"""
    # Get selected product URLs
    selected_urls = request.form.getlist('product_urls')
    
    if not selected_urls:
        return jsonify({'error': 'No products selected'}), 400
    
    # Get max reviews per product
    try:
        max_reviews = int(request.form.get('max_reviews', 50))
    except ValueError:
        max_reviews = 50
    
    # Scrape products and reviews
    products_df, reviews_df = scraper.scrape_multiple_products(selected_urls, max_reviews)
    
    if reviews_df.empty:
        return render_template('error.html', message="No reviews found for the selected products.")
    
    # Analyze reviews
    analyzed_reviews = analyzer.analyze_reviews(reviews_df)
    
    # Group reviews by product
    products_reviews = {}
    for product_id in analyzed_reviews['product_id'].unique():
        product_name = analyzed_reviews[analyzed_reviews['product_id'] == product_id]['product_name'].iloc[0]
        product_reviews = analyzed_reviews[analyzed_reviews['product_id'] == product_id]
        products_reviews[product_name] = product_reviews
    
    # Generate summary statistics for each product
    summaries = {}
    visualizations = {}
    
    for product_name, product_reviews in products_reviews.items():
        # Generate summary stats
        summaries[product_name] = analyzer.generate_summary_stats(product_reviews)
        
        # Generate visualizations
        visualizations[product_name] = analyzer.generate_visualizations(product_reviews, product_name)
    
    # Compare products if multiple products are selected
    comparison = None
    if len(products_reviews) > 1:
        comparison = analyzer.compare_products(products_reviews)
    
    return render_template(
        'results.html',
        summaries=summaries,
        visualizations=visualizations,
        comparison=comparison
    )

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)