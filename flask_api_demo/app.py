from flask import Flask, jsonify
import json

app = Flask(__name__)

@app.route('/api')
def api():
    # Read the JSON data from 'data.json' file
    with open('data.json', 'r') as file:
        data = json.load(file)
    return jsonify(data)

# Optional: Add a home route to show something at root URL
@app.route('/')
def home():
    return 'Hello, Flask is running!'

if __name__ == '__main__':
    app.run(debug=True)
