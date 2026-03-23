import json
from flask import Flask, jsonify

app = Flask(__name__)

# API Home Page
@app.route('/')
def home():
    return "<h1>Welcome to Malek Islam's API Server</h1><p>Access <b>/api/data</b> to see stored info.</p>"

# Data Endpoint
@app.route('/api/data', methods=['GET'])
def get_stored_data():
    try:
        with open('database.json', 'r') as f:
            data = json.load(f)
        return jsonify(data)
    except FileNotFoundError:
        return jsonify({"error": "Database file not found!"}), 404

if __name__ == '__main__':
    print("Server is starting on port 8080...")
    app.run(host='0.0.0.0', port=8080)
