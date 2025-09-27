from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import requests
from bs4 import BeautifulSoup
import random
import time
import logging
import os
import json

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create Flask app
app = Flask(__name__, template_folder='src/templates', static_folder='src/static')
app.secret_key = 'myntra-review-analyzer-secret-key'

class SimpleMyntraScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept-Language': 'en-US,en;q=0.9',
        }
        self.base_url = "https://www.myntra.com"
    
    def search_product(self, query):
        """Search for products on Myntra based on the query"""
        try:
            # Use the search page instead of API
            search_url = f"{self.base_url}/shop/{query.replace(' ', '-')}"
            logger.info(f"Searching products at URL: {search_url}")
            
            # For demonstration, generate sample products
            products = []
            for i in range(1, 11):  # Generate 10 sample products
                product_id = f"{i}00{random.randint(1000, 9999)}"
                product_name = f"{query.title()} Product {i}"
                product_url = f"{self.base_url}/product/{product_name.lower().replace(' ', '-')}-{product_id}"
                
                products.append({
                    'id': product_id,
                    'name': product_name,
                    'url': product_url
                })
            
            logger.info(f"Generated {len(products)} sample products")
            return products
        except Exception as e:
            logger.error(f"Error searching products: {str(e)}")
            return []
    
    def get_product_details(self, product_url):
        """Get product details from product URL"""
        try:
            # Extract product ID from URL
            product_id = product_url.split('-')[-1]
            product_name = ' '.join(product_url.split('/')[-1].split('-')[:-1]).title()
            
            # Generate sample product details
            return {
                'id': product_id,
                'name': product_name,
                'brand': f"Brand {random.randint(1, 10)}",
                'price': f"₹{random.randint(500, 5000)}",
                'rating': f"{random.randint(30, 50)/10:.1f}",
                'image_url': f"https://assets.myntassets.com/h_720,q_90,w_540/v1/assets/images/productimage/{product_id}_1.jpg",
                'url': product_url
            }
        except Exception as e:
            logger.error(f"Error getting product details: {str(e)}")
            return {}
    
    def get_product_reviews(self, product_id, max_reviews=100):
        """Generate sample reviews for a product"""
        try:
            logger.info(f"Generating reviews for product ID: {product_id}")
            reviews = []
            
            # Sample review templates
            positive_templates = [
                "Great product! I love the {feature}.",
                "Excellent quality and fast delivery. The {feature} is amazing.",
                "Worth every penny. The {feature} exceeded my expectations.",
                "I'm very satisfied with this purchase. The {feature} is perfect.",
                "Highly recommend this product. The {feature} is outstanding."
            ]
            
            neutral_templates = [
                "Decent product. The {feature} is okay but could be better.",
                "Average quality for the price. The {feature} is acceptable.",
                "Not bad, not great. The {feature} is just as expected.",
                "It's alright. The {feature} works as advertised.",
                "Reasonable product. The {feature} is standard."
            ]
            
            negative_templates = [
                "Disappointed with this purchase. The {feature} is poor.",
                "Not worth the money. The {feature} is subpar.",
                "Expected better quality. The {feature} is disappointing.",
                "Would not recommend. The {feature} doesn't work well.",
                "Regret buying this. The {feature} is terrible."
            ]
            
            features = [
                "design", "quality", "material", "fit", "comfort", "durability",
                "color", "style", "price", "delivery", "packaging", "customer service"
            ]
            
            # Generate reviews
            num_reviews = min(max_reviews, 20)  # Generate at most 20 reviews
            
            for i in range(num_reviews):
                # Determine rating and template
                rating_distribution = [5, 5, 4, 4, 4, 3, 3, 2, 1]  # Weighted towards positive
                rating = random.choice(rating_distribution)
                
                if rating >= 4:
                    template = random.choice(positive_templates)
                elif rating >= 3:
                    template = random.choice(neutral_templates)
                else:
                    template = random.choice(negative_templates)
                
                # Select random feature
                feature = random.choice(features)
                
                # Generate review text
                review_text = template.format(feature=feature)
                
                # Add some variation
                if random.random() > 0.7:
                    review_text += f" Would {'' if rating >= 3 else 'not '}buy again."
                
                # Generate dates within the last 3 months
                days_ago = random.randint(1, 90)
                date = time.strftime("%Y-%m-%d", time.localtime(time.time() - days_ago * 86400))
                
                # Create review data
                review_data = {
                    'id': f"review_{product_id}_{i}",
                    'user': f"User{random.randint(1000, 9999)}",
                    'rating': rating,
                    'title': f"{rating}/5 stars",
                    'text': review_text,
                    'date': date,
                    'verified': random.random() > 0.3  # 70% chance of being verified
                }
                
                reviews.append(review_data)
            
            logger.info(f"Generated {len(reviews)} reviews for product ID: {product_id}")
            return reviews
        except Exception as e:
            logger.error(f"Error getting product reviews: {str(e)}")
            return []
    
    def scrape_multiple_products(self, product_urls, max_reviews_per_product=50):
        """Process multiple products and generate their reviews"""
        all_products = []
        all_reviews = []
        
        # Log the received product URLs for debugging
        logger.info(f"Received product URLs: {product_urls}")
        
        # Ensure product_urls is a list
        if isinstance(product_urls, str):
            product_urls = [product_urls]
        
        for url in product_urls:
            # Get product details
            product = self.get_product_details(url)
            
            if not product:
                logger.warning(f"Could not get details for product URL: {url}")
                continue
                
            all_products.append(product)
            
            # Get product reviews
            product_id = product['id']
            reviews = self.get_product_reviews(product_id, max_reviews_per_product)
            
            # Add product info to each review
            for review in reviews:
                review['product_id'] = product_id
                review['product_name'] = product['name']
                all_reviews.append(review)
        
        logger.info(f"Processed {len(all_products)} products with {len(all_reviews)} reviews")
        return all_products, all_reviews

# Initialize scraper
scraper = SimpleMyntraScraper()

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
    
    # Log the form data for debugging
    logger.info(f"Form data: {request.form}")
    logger.info(f"Selected URLs: {selected_urls}")
    
    if not selected_urls:
        return render_template('error.html', message="No products selected. Please select at least one product to analyze.")
    
    # Get max reviews per product
    try:
        max_reviews = int(request.form.get('max_reviews', 50))
    except ValueError:
        max_reviews = 50
    
    # Scrape products and reviews
    try:
        products, reviews = scraper.scrape_multiple_products(selected_urls, max_reviews)
        
        if not products or not reviews:
            return render_template('error.html', message="No reviews found for the selected products.")
    except Exception as e:
        logger.error(f"Error in analyze_products: {str(e)}")
        return render_template('error.html', message=f"An error occurred while analyzing products: {str(e)}")
    
    # Prepare data for template
    product_data = {}
    for product in products:
        product_id = product['id']
        product_data[product_id] = {
            'name': product['name'],
            'brand': product['brand'],
            'price': product['price'],
            'rating': product['rating'],
            'image_url': product.get('image_url', ''),
            'url': product['url'],
            'reviews': []
        }
    
    # Group reviews by product
    for review in reviews:
        product_id = review['product_id']
        if product_id in product_data:
            product_data[product_id]['reviews'].append(review)
    
    # Calculate simple statistics for each product
    for product_id, data in product_data.items():
        reviews = data['reviews']
        if reviews:
            # Calculate average rating
            avg_rating = sum(review['rating'] for review in reviews) / len(reviews)
            data['avg_rating'] = round(avg_rating, 1)
            
            # Count ratings by score
            rating_counts = {i: 0 for i in range(1, 6)}
            for review in reviews:
                rating = review['rating']
                rating_counts[rating] = rating_counts.get(rating, 0) + 1
            data['rating_counts'] = rating_counts
            
            # Simple sentiment analysis
            positive = sum(1 for review in reviews if review['rating'] >= 4)
            neutral = sum(1 for review in reviews if review['rating'] == 3)
            negative = sum(1 for review in reviews if review['rating'] <= 2)
            total = len(reviews)
            
            # Calculate average sentiment score (5 for positive, 3 for neutral, 1 for negative)
            avg_sentiment = (positive * 5 + neutral * 3 + negative * 1) / total if total > 0 else 0
            
            data['sentiment'] = {
                'positive': round(positive / total * 100),
                'neutral': round(neutral / total * 100),
                'negative': round(negative / total * 100),
                'average': round(avg_sentiment, 1)
            }
    
    # Format data to match the expected template structure
    summaries = {}
    
    # Process each product to create proper summary format
    for product_id, data in product_data.items():
        # Use the avg_rating we calculated earlier or default to 0
        avg_rating = data.get('avg_rating', 0)
        reviews = data.get('reviews', [])
        
        # Get sentiment counts for distribution
        positive = sum(1 for review in reviews if review['rating'] >= 4)
        neutral = sum(1 for review in reviews if review['rating'] == 3)
        negative = sum(1 for review in reviews if review['rating'] <= 2)
        
        # Create a summary object with the required structure
        summaries[product_id] = {
            'name': data['name'],
            'brand': data['brand'],
            'avg_rating': avg_rating,  # Consistent naming with the rest of the code
            'average_rating': avg_rating,  # Add the average_rating attribute for template
            'rating_counts': data.get('rating_counts', {}),
            # Convert rating_counts keys to strings for the template
            'rating_distribution': {str(k): v for k, v in data.get('rating_counts', {}).items()},
            'sentiment': data.get('sentiment', {}),
            'average_sentiment': data.get('sentiment', {}).get('average', 0),
            'sentiment_distribution': {
                'positive': positive,
                'neutral': neutral,
                'negative': negative
            },
            'total_reviews': len(reviews),
            'image_url': data.get('image_url', ''),
            'url': data['url']
        }
    
    # Create the results structure expected by the template
    results = {
        'summaries': summaries,
        'products': product_data
    }
    
    # Add empty visualizations and comparison dictionaries to prevent template errors
    visualizations = {}
    comparison = None
    
    return render_template('results.html', results=results, visualizations=visualizations, comparison=comparison)

@app.route('/api/analyze', methods=['POST'])
def api_analyze_products():
    """API endpoint for analyzing products"""
    data = request.json
    
    if not data or 'product_urls' not in data:
        return jsonify({'error': 'No products provided'}), 400
    
    selected_urls = data['product_urls']
    max_reviews = data.get('max_reviews', 50)
    
    # Scrape products and reviews
    products, reviews = scraper.scrape_multiple_products(selected_urls, max_reviews)
    
    # Prepare response
    response = {
        'products': products,
        'reviews': reviews
    }
    
    return jsonify(response)

if __name__ == '__main__':
    # Set higher log level for Werkzeug to reduce console noise
    werkzeug_logger = logging.getLogger('werkzeug')
    werkzeug_logger.setLevel(logging.WARNING)
    
    # Run the app
    port = int(os.environ.get('PORT', 5000))
    app.run(host='127.0.0.1', port=port, debug=True)