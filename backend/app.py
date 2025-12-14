from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
import os

app = Flask(__name__)
CORS(app)

# MongoDB connection
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://mongodb:27017/todoapp')
client = MongoClient(MONGO_URI)
db = client.todoapp
todos_collection = db.todos

@app.route('/')
def home():
    return jsonify({"message": "Backend is running"})

@app.route('/get/alltodos', methods=['GET'])
def get_all_todos():
    try:
        todos = list(todos_collection.find())
        # Convert ObjectId to string for JSON serialization
        for todo in todos:
            todo['_id'] = str(todo['_id'])
        return jsonify({"todos": todos})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/add/', methods=['POST'])
def add_todo():
    try:
        data = request.get_json()
        if not data or 'task' not in data:
            return jsonify({"error": "Task is required"}), 400
        
        todo = {
            "task": data['task'],
            "completed": False
        }
        result = todos_collection.insert_one(todo)
        todo['_id'] = str(result.inserted_id)
        
        return jsonify({"message": "Todo added successfully", "todo": todo}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)