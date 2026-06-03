"""
Similarity Matching Module for FAQ Chatbot
Uses TF-IDF Vectorizer and Cosine Similarity to find the most relevant FAQ
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from .preprocess import preprocess_text


class FAQMatcher:
    """
    A class to match user questions with FAQs using TF-IDF and Cosine Similarity.
    """
    
    def __init__(self, faqs_list):
        """
        Initialize the FAQ Matcher with a list of FAQs.
        
        Args:
            faqs_list (list): List of FAQ dictionaries with 'question' and 'answer' keys
        """
        self.faqs_list = faqs_list
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words='english',
            max_features=500,
            ngram_range=(1, 2)  # Use unigrams and bigrams
        )
        
        # Preprocess all FAQ questions
        self.processed_questions = [preprocess_text(faq['question']) for faq in faqs_list]
        
        # Fit the vectorizer on FAQ questions
        self.tfidf_matrix = self.vectorizer.fit_transform(self.processed_questions)
    
    def find_best_match(self, user_question, threshold=0.3):
        """
        Find the most similar FAQ for a given user question.
        
        Args:
            user_question (str): The user's question
            threshold (float): Minimum similarity score to consider a match (0-1)
            
        Returns:
            tuple: (best_match_dict, similarity_score, confidence_percentage)
                   Returns (None, 0, 0) if no match exceeds threshold
        """
        # Preprocess user question
        processed_question = preprocess_text(user_question)
        
        # Transform user question using the same vectorizer
        user_vector = self.vectorizer.transform([processed_question])
        
        # Calculate cosine similarity between user question and all FAQs
        similarities = cosine_similarity(user_vector, self.tfidf_matrix)[0]
        
        # Find the index of the most similar FAQ
        best_match_idx = np.argmax(similarities)
        best_similarity = similarities[best_match_idx]
        
        # Check if similarity exceeds threshold
        if best_similarity < threshold:
            return None, 0, 0
        
        # Convert similarity to confidence percentage
        confidence = min(100, round(best_similarity * 100, 2))
        
        # Get the best matching FAQ
        best_match = self.faqs_list[best_match_idx].copy()
        best_match['confidence'] = confidence
        
        return best_match, best_similarity, confidence
    
    def find_top_matches(self, user_question, top_k=3, threshold=0.2):
        """
        Find the top K most similar FAQs for a given user question.
        
        Args:
            user_question (str): The user's question
            top_k (int): Number of top matches to return
            threshold (float): Minimum similarity score to consider a match
            
        Returns:
            list: List of top K matching FAQs with similarity scores
        """
        # Preprocess user question
        processed_question = preprocess_text(user_question)
        
        # Transform user question
        user_vector = self.vectorizer.transform([processed_question])
        
        # Calculate cosine similarity
        similarities = cosine_similarity(user_vector, self.tfidf_matrix)[0]
        
        # Get top K indices
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        # Filter by threshold and collect matches
        matches = []
        for idx in top_indices:
            if similarities[idx] >= threshold:
                match = self.faqs_list[idx].copy()
                match['confidence'] = min(100, round(similarities[idx] * 100, 2))
                matches.append(match)
        
        return matches


def calculate_confidence(similarity_score):
    """
    Convert similarity score to confidence percentage.
    
    Args:
        similarity_score (float): Similarity score between 0 and 1
        
    Returns:
        float: Confidence percentage between 0 and 100
    """
    return min(100, round(similarity_score * 100, 2))
