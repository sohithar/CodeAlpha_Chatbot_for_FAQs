"""
Text Preprocessing Module for FAQ Chatbot
Handles all text cleaning and preprocessing operations using NLTK
"""

import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)

try:
    nltk.data.find('corpora/omw-1.4')
except LookupError:
    nltk.download('omw-1.4', quiet=True)


class TextPreprocessor:
    """
    A class to preprocess text for NLP tasks.
    Includes tokenization, stopword removal, and lemmatization.
    """
    
    def __init__(self):
        """Initialize the preprocessor with stopwords and lemmatizer."""
        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()
    
    def clean_text(self, text):
        """
        Clean text by removing special characters and converting to lowercase.
        
        Args:
            text (str): The text to clean
            
        Returns:
            str: Cleaned text
        """
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters and numbers
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def tokenize(self, text):
        """
        Tokenize text into words.
        
        Args:
            text (str): The text to tokenize
            
        Returns:
            list: List of tokens
        """
        return word_tokenize(text)
    
    def remove_stopwords(self, tokens):
        """
        Remove stopwords from token list.
        
        Args:
            tokens (list): List of tokens
            
        Returns:
            list: Filtered tokens without stopwords
        """
        return [token for token in tokens if token not in self.stop_words]
    
    def lemmatize(self, tokens):
        """
        Lemmatize tokens to their base form.
        
        Args:
            tokens (list): List of tokens
            
        Returns:
            list: Lemmatized tokens
        """
        return [self.lemmatizer.lemmatize(token) for token in tokens]
    
    def preprocess(self, text):
        """
        Complete preprocessing pipeline: clean -> tokenize -> remove stopwords -> lemmatize.
        
        Args:
            text (str): The text to preprocess
            
        Returns:
            str: Preprocessed text (space-separated tokens)
        """
        # Step 1: Clean text
        cleaned_text = self.clean_text(text)
        
        # Step 2: Tokenize
        tokens = self.tokenize(cleaned_text)
        
        # Step 3: Remove stopwords
        filtered_tokens = self.remove_stopwords(tokens)
        
        # Step 4: Lemmatize
        lemmatized_tokens = self.lemmatize(filtered_tokens)
        
        # Join back into string
        return ' '.join(lemmatized_tokens)


# Global preprocessor instance
preprocessor = TextPreprocessor()


def preprocess_text(text):
    """
    Convenience function to preprocess text.
    
    Args:
        text (str): The text to preprocess
        
    Returns:
        str: Preprocessed text
    """
    return preprocessor.preprocess(text)
