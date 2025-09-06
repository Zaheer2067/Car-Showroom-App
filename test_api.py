#!/usr/bin/env python3
"""
Test script for Car Showroom Management System API
This script tests all CRUD operations to ensure the API is working correctly.
"""

import requests  # pyright: ignore[reportMissingModuleSource]
import json
import time

# API base URL
BASE_URL = "http://localhost:5000/api"

def test_connection():
    """Test if the server is running"""
    try:
        response = requests.get("http://localhost:5000/")
        if response.status_code == 200:
            print("✅ Server is running")
            return True
        else:
            print(f"❌ Server returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure the Flask app is running.")
        return False

def test_create_car():
    """Test creating a new car"""
    print("\n🧪 Testing CREATE operation...")
    
    car_data = {
        "brand": "Test Brand",
        "model": "Test Model",
        "year": 2023,
        "price": 25000,
        "color": "Red",
        "mileage": 1000,
        "fuel_type": "Petrol",
        "transmission": "Automatic",
        "engine_capacity": 2.0,
        "features": ["GPS", "Bluetooth"],
        "status": "Available"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/cars", json=car_data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Car created successfully")
            print(f"   Car ID: {result.get('id')}")
            return result.get('id')
        else:
            print(f"❌ Failed to create car: {response.status_code}")
            print(f"   Response: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Error creating car: {e}")
        return None

def test_get_cars():
    """Test getting all cars"""
    print("\n🧪 Testing READ operation (all cars)...")
    
    try:
        response = requests.get(f"{BASE_URL}/cars")
        if response.status_code == 200:
            cars = response.json()
            print(f"✅ Retrieved {len(cars)} cars")
            return cars
        else:
            print(f"❌ Failed to get cars: {response.status_code}")
            return []
    except Exception as e:
        print(f"❌ Error getting cars: {e}")
        return []

def test_get_car(car_id):
    """Test getting a specific car"""
    print(f"\n🧪 Testing READ operation (single car: {car_id})...")
    
    try:
        response = requests.get(f"{BASE_URL}/cars/{car_id}")
        if response.status_code == 200:
            car = response.json()
            print("✅ Car retrieved successfully")
            print(f"   Brand: {car.get('brand')} {car.get('model')}")
            return car
        else:
            print(f"❌ Failed to get car: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Error getting car: {e}")
        return None

def test_update_car(car_id):
    """Test updating a car"""
    print(f"\n🧪 Testing UPDATE operation (car: {car_id})...")
    
    update_data = {
        "brand": "Updated Brand",
        "model": "Updated Model",
        "year": 2024,
        "price": 30000,
        "color": "Blue",
        "mileage": 2000,
        "fuel_type": "Electric",
        "transmission": "Automatic",
        "engine_capacity": 0.0,
        "features": ["GPS", "Bluetooth", "Sunroof"],
        "status": "Reserved"
    }
    
    try:
        response = requests.put(f"{BASE_URL}/cars/{car_id}", json=update_data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Car updated successfully")
            return True
        else:
            print(f"❌ Failed to update car: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error updating car: {e}")
        return False

def test_delete_car(car_id):
    """Test deleting a car"""
    print(f"\n🧪 Testing DELETE operation (car: {car_id})...")
    
    try:
        response = requests.delete(f"{BASE_URL}/cars/{car_id}")
        if response.status_code == 200:
            result = response.json()
            print("✅ Car deleted successfully")
            return True
        else:
            print(f"❌ Failed to delete car: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error deleting car: {e}")
        return False

def main():
    """Run all tests"""
    print("🚗 Car Showroom Management System - API Test Suite")
    print("=" * 50)
    
    # Test server connection
    if not test_connection():
        print("\n❌ Cannot proceed with tests. Please start the Flask server first:")
        print("   python app.py")
        return
    
    # Test CREATE
    car_id = test_create_car()
    if not car_id:
        print("\n❌ CREATE test failed. Cannot proceed with other tests.")
        return
    
    # Wait a moment for the database to update
    time.sleep(1)
    
    # Test READ (all cars)
    cars = test_get_cars()
    
    # Test READ (single car)
    car = test_get_car(car_id)
    
    # Test UPDATE
    update_success = test_update_car(car_id)
    
    # Wait a moment for the database to update
    time.sleep(1)
    
    # Test DELETE
    delete_success = test_delete_car(car_id)
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Test Summary:")
    print(f"✅ CREATE: {'PASS' if car_id else 'FAIL'}")
    print(f"✅ READ (all): {'PASS' if cars else 'FAIL'}")
    print(f"✅ READ (single): {'PASS' if car else 'FAIL'}")
    print(f"✅ UPDATE: {'PASS' if update_success else 'FAIL'}")
    print(f"✅ DELETE: {'PASS' if delete_success else 'FAIL'}")
    
    all_passed = all([car_id, cars, car, update_success, delete_success])
    print(f"\n🎯 Overall Result: {'ALL TESTS PASSED' if all_passed else 'SOME TESTS FAILED'}")
    
    if all_passed:
        print("\n🎉 Your Car Showroom Management System is working perfectly!")
        print("   You can now use the web interface at http://localhost:5000")
    else:
        print("\n⚠️  Some tests failed. Please check your MongoDB connection and configuration.")

if __name__ == "__main__":
    main()
