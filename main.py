"""
AI FAQ Chatbot - Flask Server
Main application file - Run with: python main.py
"""

from flask import Flask, render_template, request, jsonify
from utils.chatbot import load_chatbot
import json
import os
import traceback

# Initialize Flask app
app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

# Load chatbot
chatbot = load_chatbot('faq_data.json')

# Store chat history in session
chat_history = []
search_history = []

# Add CORS headers to all responses
@app.after_request
def add_cors_headers(response):
    """Add CORS headers to enable cross-origin requests"""
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST, OPTIONS, PUT, DELETE'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
    return response

@app.before_request
def handle_preflight():
    """Handle preflight requests"""
    if request.method == "OPTIONS":
        response = jsonify({'status': 'ok'})
        response.headers['Access-Control-Allow-Origin'] = '*'
        response.headers['Access-Control-Allow-Methods'] = 'GET, POST, OPTIONS, PUT, DELETE'
        response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
        return response


@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')


@app.route('/api/ask', methods=['POST'])
def ask_question():
    """Handle user questions"""
    try:
        data = request.get_json()
        user_question = data.get('question', '').strip()
        
        if not user_question:
            return jsonify({
                'status': 'error',
                'message': 'Please enter a question'
            }), 400
        
        # Get response from chatbot
        response = chatbot.get_response(user_question, confidence_threshold=0.2)
        
        # Add to search history
        search_history.append({
            'query': user_question,
            'confidence': response.get('confidence', 0)
        })
        
        # Add to chat history
        chat_history.append({
            'type': 'user',
            'message': user_question
        })
        
        chat_history.append({
            'type': 'bot',
            'message': response['answer'],
            'confidence': response.get('confidence', 0),
            'category': response.get('category', 'General'),
            'status': response.get('status', 'success')
        })
        
        return jsonify({
            'status': 'success',
            'answer': response['answer'],
            'confidence': int(response.get('confidence', 0)),
            'category': response.get('category', 'General'),
            'is_relevant': bool(response.get('is_relevant', False))
        }), 200
    
    except Exception as e:
        # Print full error traceback for debugging
        print("=" * 60)
        print("❌ ERROR in /api/ask:")
        print("=" * 60)
        traceback.print_exc()
        print("=" * 60)
        
        return jsonify({
            'status': 'error',
            'message': f'An error occurred: {str(e)}'
        }), 500


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get chatbot statistics"""
    return jsonify({
        'total_faqs': chatbot.get_total_faqs(),
        'chat_count': len([m for m in chat_history if m['type'] == 'user']),
        'categories': len(chatbot.get_faq_categories())
    }), 200


@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get all FAQ categories"""
    categories = chatbot.get_faq_categories()
    return jsonify({
        'categories': categories
    }), 200


@app.route('/api/faqs', methods=['GET'])
def get_faqs():
    """Get all FAQs or filter by category"""
    category = request.args.get('category', None)
    
    if category and category != 'All':
        faqs = chatbot.get_faqs_by_category(category)
    else:
        faqs = chatbot.get_all_faqs()
    
    return jsonify({
        'faqs': faqs,
        'count': len(faqs)
    }), 200


@app.route('/api/search', methods=['POST'])
def search_faqs():
    """Search FAQs by keyword"""
    try:
        data = request.get_json()
        keyword = data.get('keyword', '').strip()
        
        if not keyword:
            return jsonify({
                'results': [],
                'count': 0
            }), 200
        
        results = chatbot.search_faqs(keyword)
        
        return jsonify({
            'results': results,
            'count': len(results)
        }), 200
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/history', methods=['GET'])
def get_history():
    """Get chat history"""
    return jsonify({
        'chat_history': chat_history,
        'search_history': search_history
    }), 200


@app.route('/api/clear', methods=['POST'])
def clear_chat():
    """Clear chat history"""
    global chat_history, search_history
    chat_history = []
    search_history = []
    
    return jsonify({
        'status': 'success',
        'message': 'Chat cleared'
    }), 200


@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return jsonify({
        'status': 'error',
        'message': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def server_error(e):
    """Handle 500 errors"""
    return jsonify({
        'status': 'error',
        'message': 'Server error'
    }), 500


if __name__ == '__main__':
    print("=" * 60)
    print("🤖 AI FAQ Chatbot Server Starting...")
    print("=" * 60)
    print("\n✅ Server running on: http://localhost:5000")
    print("✅ Press Ctrl+C to stop the server\n")
    print("=" * 60)
    
    # Run Flask app
    app.run(
        host='localhost',
        port=5000,
        debug=True,
        use_reloader=True
    )
