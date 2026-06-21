from flask import Flask, jsonify, request
from WAF_AI import WAF4Flask 
from waitress import serve

# Create Flask App
app = Flask(__name__)

# Adding WAF_AI to Flask App
WAF4Flask.rusicadeWAF_AI(app)

# Define Flask Routes
@app.route('/')
def home():
    return """
    <html>
        <head><title>WAF-AI Protection Active</title></head>
        <body style="font-family: Arial, sans-serif; padding: 50px; text-align: center;">
            <h1>🛡️ Web Application Firewall with AI</h1>
            <h2>Welcome! Your application is protected.</h2>
            <p>This WAF uses Machine Learning to detect SQL Injection attacks in real-time.</p>
            <hr>
            <h3>Test Endpoints:</h3>
            <ul style="list-style: none;">
                <li><a href="/user/john">👤 /user/john - Normal Request</a></li>
                <li><a href="/user/admin' OR '1'='1">⚠️ /user/admin' OR '1'='1 - SQL Injection Test</a></li>
            </ul>
        </body>
    </html>
    """

@app.route('/user/<username>')
def user_profile(username):
    return jsonify({
        "status": "success",
        "user": username,
        "message": "User profile retrieved successfully",
        "protected_by": "WAF-AI"
    })

@app.route('/api/health')
def health_check():
    return jsonify({
        "status": "healthy",
        "waf": "active",
        "version": "1.0.0"
    })

# Run Flask Application with Waitress (production server)
if __name__ == "__main__":
    print("="*70)
    print("🛡️  WAF-AI (Web Application Firewall with Artificial Intelligence)")
    print("="*70)
    print("✅ AI Models Loaded Successfully")
    print("✅ Server Starting...")
    print("🌐 Access the application at: http://127.0.0.1:5000")
    print("🌐 Or from network at: http://0.0.0.0:5000")
    print("="*70)
    print("\nPress CTRL+C to stop the server\n")
    serve(app, host='0.0.0.0', port=5000, threads=4)
