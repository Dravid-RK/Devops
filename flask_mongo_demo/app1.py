from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from pymongo.errors import PyMongoError

app = Flask(__name__)


MONGO_URI = "mongodb+srv://dravidrkrishna2003:vVH5DA6Zhc9EukNg@cluster0.yyz5znr.mongodb.net/"
client = MongoClient(MONGO_URI)
db = client.mongodb 
collection = db.items

@app.route('/')
def index():
    return render_template('form.html', error=None)

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name')
    email = request.form.get('email')
    if not name or not email:
        error = "Please provide both name and email."
        return render_template('form.html', error=error)
    data = {'name': name, 'email': email}
    try:
        collection.insert_one(data)
    except PyMongoError as e:
        return render_template('form.html', error=f"Database error: {e}")
    return redirect(url_for('success'))

@app.route('/success')
def success():
    return "Data submitted successfully"

if __name__ == '__main__':
    app.run(debug=True)
