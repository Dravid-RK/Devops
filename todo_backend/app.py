from flask import Flask, request, jsonify
from flask_pymongo import PyMongo
from urllib.parse import quote_plus

app = Flask(__name__)

username = "dravidrkrishna2003"
password = "Dravid123"  
encoded_password = quote_plus(password)
mongo_uri = f"mongodb+srv://{username}:{encoded_password}@cluster0.yyz5znr.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

app.config["MONGO_URI"] = mongo_uri
mongo = PyMongo(app)

@app.route("/", methods=["GET"])
def home():
    return "API is running!"

@app.route("/submittodoitem", methods=["POST"])
def submittodoitem():
    data = request.get_json()
    item_name = data.get("itemName")
    item_description = data.get("itemDescription")
    if item_name and item_description:
        mongo.db.todoitems.insert_one({
            "itemName": item_name,
            "itemDescription": item_description
        })
        return jsonify({"message": "Item saved!"}), 200
    return jsonify({"message": "Missing data"}), 400

if __name__ == "__main__":
    app.run(port=5000, debug=True)
