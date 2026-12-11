from flask import Flask, jsonify
import socket
from datetime import datetime, timezone

app = Flask(__name__)


# Home route
@app.route('/')
def home():
    return jsonify({
        "message": "Welcome to Flask on Docker!",
        "status": "running"
    })


# Custom greeting route
@app.route('/greet/<name>')
def greet(name):
    return jsonify({
        "message": f"Hello, {name}! Welcome to Flask."
    })


# Health check route
@app.route('/health')
def health():
    return jsonify({
        "status": "healthy"
    }), 200


# Application information
@app.route('/info')
def info():
    return jsonify({
        "application": "Flask Web Application",
        "version": "1.0.0",
        "framework": "Flask"
    })


# Container information
@app.route('/container')
def container():
    return jsonify({
        "hostname": socket.gethostname(),
        "message": "Running inside a Docker container"
    })


# Server time
@app.route('/time')
def server_time():
    return jsonify({
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "timezone": "UTC"
    })


# Custom 404 error handler
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "error": "Endpoint not found",
        "status": 404
    }), 404


# Start the application
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=False)