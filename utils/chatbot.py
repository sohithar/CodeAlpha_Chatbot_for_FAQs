"""
Chatbot Module for FAQ Chatbot
Manages chatbot logic and response generation
"""

import json
from .similarity import FAQMatcher


class FAQChatbot:
    """
    Main chatbot class that uses FAQ matching to answer user questions.
    """
    
    def __init__(self, faq_file_path):
        """
        Initialize the chatbot with FAQ data.
        
        Args:
            faq_file_path (str): Path to the JSON file containing FAQs
        """
        # Load FAQs from JSON file
        with open(faq_file_path, 'r', encoding='utf-8') as file:
            self.faqs = json.load(file)
        
        # Initialize the FAQ matcher
        self.matcher = FAQMatcher(self.faqs)
        
        # Initialize chat history
        self.chat_history = []
    
    def get_response(self, user_question, confidence_threshold=0.3):
        """
        Get a response for a user question.
        
        Args:
            user_question (str): The user's question
            confidence_threshold (float): Minimum confidence to return a match
            
        Returns:
            dict: Response dictionary with answer, confidence, and metadata
        """
        # Find the best matching FAQ
        best_match, similarity, confidence = self.matcher.find_best_match(
            user_question, 
            threshold=confidence_threshold
        )
        
        # Create response dictionary
        if best_match:
            response = {
                'status': 'success',
                'answer': best_match['answer'],
                'confidence': int(confidence),
                'matched_question': best_match['question'],
                'category': best_match.get('category', 'General'),
                'is_relevant': bool(confidence >= 50)  # Explicitly convert to Python bool
            }
        else:
            response = {
                'status': 'no_match',
                'answer': "I'm not sure about that. Could you please rephrase your question or ask something else?",
                'confidence': 0,
                'matched_question': None,
                'category': None,
                'is_relevant': False
            }
        
        # Add to chat history
        self.add_to_history(user_question, response)
        
        return response
    
    def add_to_history(self, user_question, bot_response):
        """
        Add a conversation to the chat history.
        
        Args:
            user_question (str): The user's question
            bot_response (dict): The bot's response
        """
        self.chat_history.append({
            'user_question': user_question,
            'bot_response': bot_response
        })
    
    def get_chat_history(self):
        """
        Get the entire chat history.
        
        Returns:
            list: List of conversation exchanges
        """
        return self.chat_history
    
    def clear_history(self):
        """Clear the chat history."""
        self.chat_history = []
    
    def get_faq_categories(self):
        """
        Get all unique FAQ categories.
        
        Returns:
            list: List of unique categories
        """
        categories = set()
        for faq in self.faqs:
            if 'category' in faq:
                categories.add(faq['category'])
        return sorted(list(categories))
    
    def get_faqs_by_category(self, category):
        """
        Get all FAQs in a specific category.
        
        Args:
            category (str): The category to filter by
            
        Returns:
            list: List of FAQs in the category
        """
        return [faq for faq in self.faqs if faq.get('category') == category]
    
    def get_all_faqs(self):
        """
        Get all FAQs.
        
        Returns:
            list: Complete list of FAQs
        """
        return self.faqs
    
    def get_total_faqs(self):
        """
        Get the total number of FAQs.
        
        Returns:
            int: Total number of FAQs
        """
        return len(self.faqs)
    
    def search_faqs(self, keyword):
        """
        Search FAQs by keyword.
        
        Args:
            keyword (str): Keyword to search for
            
        Returns:
            list: Matching FAQs
        """
        keyword_lower = keyword.lower()
        results = []
        
        for faq in self.faqs:
            if (keyword_lower in faq['question'].lower() or 
                keyword_lower in faq['answer'].lower()):
                results.append(faq)
        
        return results


def load_chatbot(faq_file_path):
    """
    Load and initialize the chatbot.
    
    Args:
        faq_file_path (str): Path to FAQ JSON file
        
    Returns:
        FAQChatbot: Initialized chatbot instance
    """
    return FAQChatbot(faq_file_path)
