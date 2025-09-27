import os
import json
import pandas as pd
from flask import Flask, render_template, request, jsonify, redirect, url_for, session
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
app.secret_key = os.environ.get('SECRET_KEY', 'myntra-review-analyzer-secret-key')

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
    
    # Store products in session
    session['products'] = products
    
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
    topics = {}
    
    for product_name, product_reviews in products_reviews.items():
        # Generate summary stats
        summaries[product_name] = analyzer.generate_summary_stats(product_reviews)
        
        # Extract topics
        topics[product_name] = analyzer.extract_topics(product_reviews)
        
        # Generate visualizations
        visualizations[product_name] = analyzer.generate_visualizations(product_reviews, product_name)
    
    # Compare products if multiple products are selected
    comparison = None
    if len(products_reviews) > 1:
        comparison = analyzer.compare_products(products_reviews)
    
    # Save analysis results
    analysis_results = {
        'products': products_df.to_dict(orient='records'),
        'summaries': summaries,
        'topics': topics,
        'comparison': comparison
    }
    
    results_file = 'static/data/analysis_results.json'
    analyzer.save_analysis_results(analysis_results, results_file)
    
    # Store results in session
    session['analysis_results'] = results_file
    session['visualizations'] = visualizations
    session['comparison'] = comparison
    
    return redirect(url_for('results'))

@app.route('/results')
def results():
    """Display analysis results"""
    # Get results from session
    results_file = session.get('analysis_results')
    visualizations = session.get('visualizations')
    comparison = session.get('comparison')
    
    if not results_file or not os.path.exists(results_file):
        return render_template('error.html', message="No analysis results found.")
    
    # Load analysis results
    with open(results_file, 'r') as f:
        analysis_results = json.load(f)
    
    return render_template(
        'results.html',
        results=analysis_results,
        visualizations=visualizations,
        comparison=comparison
    )

@app.route('/api/products/search', methods=['GET'])
def api_search_products():
    """API endpoint to search for products"""
    query = request.args.get('query', '')
    
    if not query:
        return jsonify({'error': 'No search query provided'}), 400
    
    # Search for products
    products = scraper.search_product(query)
    
    return jsonify({'products': products})

@app.route('/api/products/analyze', methods=['POST'])
def api_analyze_products():
    """API endpoint to analyze products"""
    data = request.json
    
    if not data or 'product_urls' not in data:
        return jsonify({'error': 'No products provided'}), 400
    
    # Get product URLs and max reviews
    product_urls = data.get('product_urls', [])
    max_reviews = data.get('max_reviews', 50)
    
    if not product_urls:
        return jsonify({'error': 'No products provided'}), 400
    
    # Scrape products and reviews
    products_df, reviews_df = scraper.scrape_multiple_products(product_urls, max_reviews)
    
    if reviews_df.empty:
        return jsonify({'error': 'No reviews found for the selected products'}), 404
    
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
    topics = {}
    
    for product_name, product_reviews in products_reviews.items():
        # Generate summary stats
        summaries[product_name] = analyzer.generate_summary_stats(product_reviews)
        
        # Extract topics
        topics[product_name] = analyzer.extract_topics(product_reviews)
    
    # Compare products if multiple products are selected
    comparison = None
    if len(products_reviews) > 1:
        comparison = analyzer.compare_products(products_reviews)
    
    # Prepare response
    response = {
        'products': products_df.to_dict(orient='records'),
        'summaries': summaries,
        'topics': topics,
        'comparison': comparison
    }
    
    return jsonify(response)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='127.0.0.1', port=port, debug=True)