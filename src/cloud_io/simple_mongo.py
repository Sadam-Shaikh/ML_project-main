import pandas as pd
import pymongo
from pymongo import MongoClient
import os, sys
from src.constants import *
from src.exception import CustomException

class SimpleMongoIO:
    """Simplified MongoDB connection without database_connect dependency"""
    
    def __init__(self):
        try:
            # MongoDB connection string
            mongo_db_url = "mongodb+srv://imran:TdPLW9Ad0OzpSSD2@cluster0.fv0lm61.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
            
            if mongo_db_url is None:
                raise Exception(f"Environment key: {MONGODB_URL_KEY} is not set.")
            
            # Connect to MongoDB
            self.client = MongoClient(mongo_db_url)
            self.database = self.client[MONGO_DATABASE_NAME]
            
        except Exception as e:
            print(f"Warning: Could not connect to MongoDB: {e}")
            print("App will work with local storage only")
            self.client = None
            self.database = None

    def store_reviews(self, product_name: str, reviews: pd.DataFrame):
        """Store reviews in MongoDB"""
        try:
            if self.database is None:
                print("MongoDB not available, storing locally...")
                # Store locally as CSV
                filename = f"reviews_{product_name.replace(' ', '_')}.csv"
                reviews.to_csv(filename, index=False)
                print(f"Reviews saved to {filename}")
                return
            
            collection_name = product_name.replace(" ", "_")
            collection = self.database[collection_name]
            
            # Convert DataFrame to list of dictionaries
            reviews_dict = reviews.to_dict('records')
            
            # Insert documents
            if reviews_dict:
                collection.insert_many(reviews_dict)
                print(f"Stored {len(reviews_dict)} reviews in MongoDB")
            
        except Exception as e:
            print(f"Error storing reviews: {e}")
            # Fallback to local storage
            filename = f"reviews_{product_name.replace(' ', '_')}.csv"
            reviews.to_csv(filename, index=False)
            print(f"Reviews saved locally to {filename}")

    def get_reviews(self, product_name: str):
        """Get reviews from MongoDB"""
        try:
            if self.database is None:
                print("MongoDB not available, trying local files...")
                # Try to load from local CSV
                filename = f"reviews_{product_name.replace(' ', '_')}.csv"
                if os.path.exists(filename):
                    return pd.read_csv(filename)
                else:
                    return None
            
            collection_name = product_name.replace(" ", "_")
            collection = self.database[collection_name]
            
            # Get all documents from collection
            cursor = collection.find({})
            data = list(cursor)
            
            if data:
                # Convert to DataFrame
                df = pd.DataFrame(data)
                # Remove MongoDB _id field if present
                if '_id' in df.columns:
                    df = df.drop('_id', axis=1)
                return df
            else:
                return None
                
        except Exception as e:
            print(f"Error getting reviews: {e}")
            # Try local file as fallback
            filename = f"reviews_{product_name.replace(' ', '_')}.csv"
            if os.path.exists(filename):
                return pd.read_csv(filename)
            return None

    def get_available_products(self):
        """Get list of available product collections"""
        try:
            if self.database is None:
                # Check local files
                csv_files = [f for f in os.listdir('.') if f.startswith('reviews_') and f.endswith('.csv')]
                return [f.replace('reviews_', '').replace('.csv', '').replace('_', ' ') for f in csv_files]
            
            collection_names = self.database.list_collection_names()
            return [name.replace('_', ' ') for name in collection_names]
            
        except Exception as e:
            print(f"Error getting available products: {e}")
            return []
