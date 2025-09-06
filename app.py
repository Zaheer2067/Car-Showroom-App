from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_cors import CORS
from pymongo import MongoClient
from bson import ObjectId
import os
from dotenv import load_dotenv  # pyright: ignore[reportMissingImports]
from config import Config

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# MongoDB connection
MONGODB_URI = Config.MONGODB_URI
DB_NAME = Config.DB_NAME






cars_collection = None # Initialize to None

try:
    client = MongoClient(MONGODB_URI)
    db = client[DB_NAME]
    cars_collection = db.cars
    print("Connected to MongoDB successfully!")
except Exception as e:
    print(f"Error connecting to MongoDB: {e}")
    print("Please ensure MongoDB is running and MONGODB_URI is correct.")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/cars', methods=['GET'])
def get_cars():
    if cars_collection is None:
        return jsonify({'error': 'Database not connected'}), 500
    try:
        cars = list(cars_collection.find())
        # Convert ObjectId to string for JSON serialization
        for car in cars:
            car['_id'] = str(car['_id'])
        return jsonify(cars)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/cars', methods=['POST'])
def add_car():
    if cars_collection is None:
        return jsonify({'error': 'Database not connected'}), 500
    try:
        data = request.get_json()
        car_data = {
            'brand': data.get('brand'),
            'model': data.get('model'),
            'year': data.get('year'),
            'price': data.get('price'),
            'color': data.get('color'),
            'mileage': data.get('mileage'),
            'fuel_type': data.get('fuel_type'),
            'transmission': data.get('transmission'),
            'engine_capacity': data.get('engine_capacity'),
            'features': data.get('features', []),
            'status': data.get('status', 'Available')
        }
        
        result = cars_collection.insert_one(car_data)
        return jsonify({'message': 'Car added successfully', 'id': str(result.inserted_id)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/cars/<car_id>', methods=['PUT'])
def update_car(car_id):
    if cars_collection is None:
        return jsonify({'error': 'Database not connected'}), 500
    try:
        data = request.get_json()
        car_data = {
            'brand': data.get('brand'),
            'model': data.get('model'),
            'year': data.get('year'),
            'price': data.get('price'),
            'color': data.get('color'),
            'mileage': data.get('mileage'),
            'fuel_type': data.get('fuel_type'),
            'transmission': data.get('transmission'),
            'engine_capacity': data.get('engine_capacity'),
            'features': data.get('features', []),
            'status': data.get('status', 'Available')
        }
        
        result = cars_collection.update_one(
            {'_id': ObjectId(car_id)},
            {'$set': car_data}
        )
        
        if result.modified_count > 0:
            return jsonify({'message': 'Car updated successfully'})
        else:
            return jsonify({'error': 'Car not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/cars/<car_id>', methods=['DELETE'])
def delete_car(car_id):
    if cars_collection is None:
        return jsonify({'error': 'Database not connected'}), 500
    try:
        result = cars_collection.delete_one({'_id': ObjectId(car_id)})
        
        if result.deleted_count > 0:
            return jsonify({'message': 'Car deleted successfully'})
        else:
            return jsonify({'error': 'Car not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/cars/<car_id>', methods=['GET'])
def get_car(car_id):
    if cars_collection is None:
        return jsonify({'error': 'Database not connected'}), 500
    try:
        car = cars_collection.find_one({'_id': ObjectId(car_id)})
        if car:
            car['_id'] = str(car['_id'])
            return jsonify(car)
        else:
            return jsonify({'error': 'Car not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
