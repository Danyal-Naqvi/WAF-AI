import os
import sys
from flask import Flask, jsonify
from WAF_AI import WAF4Flask 
from waitress import serve

# Create Flask App
app = Flask(__name__)

# Adding WAF_AI to Flask App
WAF4Flask.rusicadeWAF_AI(app)

# Define Flask Routes
@app.route('/')
def home():
    return "Welcome to the Flask App with WAF-AI!"

@app.route('/user/<username>')
def user_profile(username):
    # Example route to simulate user profile response
    return jsonify({"user": username})

# Run Flask Application with Waitress (production server)
if __name__ == "__main__":
    print("="*60)
    print("WAF-AI Flask Application Starting...")
    print("Server running on: http://127.0.0.1:5000")
    print("="*60)
    serve(app, host='0.0.0.0', port=5000)
