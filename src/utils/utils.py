import os
import json
import time
import logging
from datetime import datetime
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def create_directory_if_not_exists(directory_path):
    """
    Create a directory if it doesn't exist
    
    Args:
        directory_path (str): Path to the directory
    """
    Path(directory_path).mkdir(parents=True, exist_ok=True)

def save_to_json(data, file_path):
    """
    Save data to a JSON file
    
    Args:
        data (dict): Data to save
        file_path (str): Path to the JSON file
    """
    try:
        # Create directory if it doesn't exist
        directory = os.path.dirname(file_path)
        create_directory_if_not_exists(directory)
        
        # Save data to JSON file
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        
        logger.info(f"Data saved to {file_path}")
        return True
    except Exception as e:
        logger.error(f"Error saving data to {file_path}: {e}")
        return False

def load_from_json(file_path):
    """
    Load data from a JSON file
    
    Args:
        file_path (str): Path to the JSON file
        
    Returns:
        dict: Data from the JSON file
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        logger.info(f"Data loaded from {file_path}")
        return data
    except FileNotFoundError:
        logger.warning(f"File not found: {file_path}")
        return None
    except Exception as e:
        logger.error(f"Error loading data from {file_path}: {e}")
        return None

def rate_limit(delay=1.5):
    """
    Rate limiting decorator to add delay between function calls
    
    Args:
        delay (float): Delay in seconds
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            time.sleep(delay)
            return func(*args, **kwargs)
        return wrapper
    return decorator

def generate_filename(prefix, extension='json'):
    """
    Generate a filename with timestamp
    
    Args:
        prefix (str): Prefix for the filename
        extension (str): File extension
        
    Returns:
        str: Generated filename
    """
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    return f"{prefix}_{timestamp}.{extension}"

def clean_text(text):
    """
    Clean text by removing extra whitespace and special characters
    
    Args:
        text (str): Text to clean
        
    Returns:
        str: Cleaned text
    """
    if not text:
        return ""
    
    # Replace multiple whitespace with a single space
    text = ' '.join(text.split())
    
    # Remove special characters if needed
    # text = re.sub(r'[^\w\s]', '', text)
    
    return text.strip()

def truncate_text(text, max_length=100):
    """
    Truncate text to a maximum length
    
    Args:
        text (str): Text to truncate
        max_length (int): Maximum length
        
    Returns:
        str: Truncated text
    """
    if not text:
        return ""
    
    if len(text) <= max_length:
        return text
    
    return text[:max_length] + '...'