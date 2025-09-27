import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.decomposition import LatentDirichletAllocation
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import nltk
import re
import logging
import os
import json

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Download NLTK resources
try:
    nltk.download('vader_lexicon', quiet=True)
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    nltk.download('wordnet', quiet=True)
except Exception as e:
    logger.warning(f"Failed to download NLTK resources: {str(e)}")

class ReviewAnalyzer:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        self.sentiment_analyzer = SentimentIntensityAnalyzer()
        
    def preprocess_text(self, text):
        """
        Preprocess text by removing special characters, converting to lowercase,
        tokenizing, removing stopwords, and lemmatizing
        
        Args:
            text (str): Text to preprocess
            
        Returns:
            str: Preprocessed text
        """
        if not isinstance(text, str) or not text.strip():
            return ""
            
        # Convert to lowercase and remove special characters
        text = re.sub(r'[^\w\s]', '', text.lower())
        
        # Tokenize
        tokens = word_tokenize(text)
        
        # Remove stopwords and lemmatize
        tokens = [self.lemmatizer.lemmatize(token) for token in tokens if token not in self.stop_words]
        
        return " ".join(tokens)
    
    def analyze_sentiment(self, text):
        """
        Analyze sentiment of text using VADER
        
        Args:
            text (str): Text to analyze
            
        Returns:
            dict: Sentiment scores (compound, positive, negative, neutral)
        """
        if not isinstance(text, str) or not text.strip():
            return {'compound': 0, 'pos': 0, 'neg': 0, 'neu': 1}
            
        return self.sentiment_analyzer.polarity_scores(text)
    
    def analyze_reviews(self, reviews_df):
        """
        Analyze reviews dataframe
        
        Args:
            reviews_df (DataFrame): DataFrame containing reviews
            
        Returns:
            DataFrame: DataFrame with added analysis columns
        """
        # Create a copy to avoid modifying the original
        df = reviews_df.copy()
        
        # Ensure required columns exist
        required_cols = ['text', 'rating']
        for col in required_cols:
            if col not in df.columns:
                logger.error(f"Required column '{col}' not found in reviews dataframe")
                return df
        
        # Preprocess review text
        df['processed_text'] = df['text'].apply(self.preprocess_text)
        
        # Analyze sentiment
        sentiment_scores = df['text'].apply(self.analyze_sentiment)
        df['sentiment_compound'] = sentiment_scores.apply(lambda x: x['compound'])
        df['sentiment_positive'] = sentiment_scores.apply(lambda x: x['pos'])
        df['sentiment_negative'] = sentiment_scores.apply(lambda x: x['neg'])
        df['sentiment_neutral'] = sentiment_scores.apply(lambda x: x['neu'])
        
        # Categorize sentiment
        df['sentiment_category'] = df['sentiment_compound'].apply(
            lambda score: 'positive' if score >= 0.05 else ('negative' if score <= -0.05 else 'neutral')
        )
        
        # Convert rating to numeric if it's not
        if df['rating'].dtype == 'object':
            df['rating'] = pd.to_numeric(df['rating'], errors='coerce')
        
        return df
    
    def generate_summary_stats(self, df):
        """
        Generate summary statistics for reviews
        
        Args:
            df (DataFrame): DataFrame with analyzed reviews
            
        Returns:
            dict: Summary statistics
        """
        summary = {}
        
        # Basic stats
        summary['total_reviews'] = len(df)
        summary['average_rating'] = df['rating'].mean()
        summary['rating_distribution'] = df['rating'].value_counts().sort_index().to_dict()
        
        # Sentiment stats
        summary['sentiment_distribution'] = df['sentiment_category'].value_counts().to_dict()
        summary['average_sentiment'] = df['sentiment_compound'].mean()
        
        # Rating distribution by sentiment
        rating_by_sentiment = df.groupby('sentiment_category')['rating'].mean().to_dict()
        summary['rating_by_sentiment'] = rating_by_sentiment
        
        return summary
    
    def extract_topics(self, df, num_topics=5, num_words=10):
        """
        Extract topics from review text using LDA
        
        Args:
            df (DataFrame): DataFrame with analyzed reviews
            num_topics (int): Number of topics to extract
            num_words (int): Number of words per topic
            
        Returns:
            dict: Topics with top words
        """
        # Create document-term matrix
        vectorizer = CountVectorizer(max_df=0.95, min_df=2, stop_words='english')
        dtm = vectorizer.fit_transform(df['processed_text'].fillna(''))
        
        # Create and fit LDA model
        lda = LatentDirichletAllocation(n_components=num_topics, random_state=42)
        lda.fit(dtm)
        
        # Get feature names
        feature_names = vectorizer.get_feature_names_out()
        
        # Extract topics
        topics = {}
        for topic_idx, topic in enumerate(lda.components_):
            top_words_idx = topic.argsort()[:-num_words-1:-1]
            top_words = [feature_names[i] for i in top_words_idx]
            topics[f'Topic {topic_idx+1}'] = top_words
        
        return topics
    
    def generate_visualizations(self, df, product_name, output_dir='static/images'):
        """
        Generate visualizations for review analysis
        
        Args:
            df (DataFrame): DataFrame with analyzed reviews
            product_name (str): Name of the product
            output_dir (str): Directory to save visualizations
            
        Returns:
            dict: Paths to visualization files
        """
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        visualizations = {}
        
        # 1. Rating Distribution
        fig = px.histogram(
            df, x='rating', 
            title=f'Rating Distribution for {product_name}',
            labels={'rating': 'Rating', 'count': 'Number of Reviews'},
            nbins=5, color_discrete_sequence=['#636EFA']
        )
        fig.update_layout(bargap=0.1)
        rating_dist_path = f"{output_dir}/rating_distribution_{product_name.replace(' ', '_')}.html"
        fig.write_html(rating_dist_path)
        visualizations['rating_distribution'] = rating_dist_path
        
        # 2. Sentiment Distribution
        fig = px.pie(
            df, names='sentiment_category',
            title=f'Sentiment Distribution for {product_name}',
            color='sentiment_category',
            color_discrete_map={'positive': '#00CC96', 'neutral': '#FFA15A', 'negative': '#EF553B'}
        )
        sentiment_dist_path = f"{output_dir}/sentiment_distribution_{product_name.replace(' ', '_')}.html"
        fig.write_html(sentiment_dist_path)
        visualizations['sentiment_distribution'] = sentiment_dist_path
        
        # 3. Rating vs Sentiment
        fig = px.scatter(
            df, x='rating', y='sentiment_compound',
            title=f'Rating vs Sentiment for {product_name}',
            labels={'rating': 'Rating', 'sentiment_compound': 'Sentiment Score'},
            color='sentiment_category',
            color_discrete_map={'positive': '#00CC96', 'neutral': '#FFA15A', 'negative': '#EF553B'}
        )
        rating_vs_sentiment_path = f"{output_dir}/rating_vs_sentiment_{product_name.replace(' ', '_')}.html"
        fig.write_html(rating_vs_sentiment_path)
        visualizations['rating_vs_sentiment'] = rating_vs_sentiment_path
        
        # 4. Sentiment Over Time (if date column exists)
        if 'date' in df.columns and df['date'].notna().any():
            try:
                df['date'] = pd.to_datetime(df['date'])
                df_time = df.set_index('date').resample('D')['sentiment_compound'].mean().reset_index()
                
                fig = px.line(
                    df_time, x='date', y='sentiment_compound',
                    title=f'Sentiment Trend Over Time for {product_name}',
                    labels={'date': 'Date', 'sentiment_compound': 'Average Sentiment'}
                )
                sentiment_time_path = f"{output_dir}/sentiment_time_{product_name.replace(' ', '_')}.html"
                fig.write_html(sentiment_time_path)
                visualizations['sentiment_time'] = sentiment_time_path
            except Exception as e:
                logger.warning(f"Could not create time-based visualization: {str(e)}")
        
        return visualizations
    
    def compare_products(self, products_reviews_dict, output_dir='static/images'):
        """
        Compare multiple products based on their reviews
        
        Args:
            products_reviews_dict (dict): Dictionary mapping product names to their analyzed review DataFrames
            output_dir (str): Directory to save visualizations
            
        Returns:
            dict: Comparison results and visualization paths
        """
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        comparison = {
            'products': list(products_reviews_dict.keys()),
            'metrics': {},
            'visualizations': {}
        }
        
        # Calculate metrics for each product
        avg_ratings = {}
        avg_sentiments = {}
        positive_percentages = {}
        
        for product, df in products_reviews_dict.items():
            avg_ratings[product] = df['rating'].mean()
            avg_sentiments[product] = df['sentiment_compound'].mean()
            positive_percentages[product] = (df['sentiment_category'] == 'positive').mean() * 100
        
        comparison['metrics']['average_rating'] = avg_ratings
        comparison['metrics']['average_sentiment'] = avg_sentiments
        comparison['metrics']['positive_percentage'] = positive_percentages
        
        # 1. Average Rating Comparison
        fig = px.bar(
            x=list(avg_ratings.keys()), y=list(avg_ratings.values()),
            title='Average Rating Comparison',
            labels={'x': 'Product', 'y': 'Average Rating'},
            color=list(avg_ratings.keys())
        )
        avg_rating_path = f"{output_dir}/avg_rating_comparison.html"
        fig.write_html(avg_rating_path)
        comparison['visualizations']['average_rating'] = avg_rating_path
        
        # 2. Sentiment Comparison
        fig = px.bar(
            x=list(avg_sentiments.keys()), y=list(avg_sentiments.values()),
            title='Average Sentiment Comparison',
            labels={'x': 'Product', 'y': 'Average Sentiment Score'},
            color=list(avg_sentiments.keys())
        )
        avg_sentiment_path = f"{output_dir}/avg_sentiment_comparison.html"
        fig.write_html(avg_sentiment_path)
        comparison['visualizations']['average_sentiment'] = avg_sentiment_path
        
        # 3. Positive Review Percentage
        fig = px.bar(
            x=list(positive_percentages.keys()), y=list(positive_percentages.values()),
            title='Positive Review Percentage Comparison',
            labels={'x': 'Product', 'y': 'Positive Reviews (%)'},
            color=list(positive_percentages.keys())
        )
        positive_pct_path = f"{output_dir}/positive_pct_comparison.html"
        fig.write_html(positive_pct_path)
        comparison['visualizations']['positive_percentage'] = positive_pct_path
        
        # 4. Rating Distribution Comparison
        rating_counts = {}
        for product, df in products_reviews_dict.items():
            rating_counts[product] = df['rating'].value_counts().sort_index().to_dict()
        
        # Convert to format suitable for plotting
        rating_data = []
        for product, counts in rating_counts.items():
            for rating, count in counts.items():
                rating_data.append({
                    'Product': product,
                    'Rating': rating,
                    'Count': count
                })
        
        rating_df = pd.DataFrame(rating_data)
        
        fig = px.bar(
            rating_df, x='Rating', y='Count', color='Product',
            title='Rating Distribution Comparison',
            barmode='group'
        )
        rating_dist_path = f"{output_dir}/rating_dist_comparison.html"
        fig.write_html(rating_dist_path)
        comparison['visualizations']['rating_distribution'] = rating_dist_path
        
        return comparison
    
    def save_analysis_results(self, results, output_file):
        """
        Save analysis results to a JSON file
        
        Args:
            results (dict): Analysis results
            output_file (str): Path to output file
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            with open(output_file, 'w') as f:
                json.dump(results, f, indent=4)
            return True
        except Exception as e:
            logger.error(f"Error saving analysis results: {str(e)}")
            return False