#!/usr/bin/env python3
"""
Sample data script for Car Showroom Management System
This script adds sample car data to your MongoDB database for testing purposes.
"""

from pymongo import MongoClient
import os
from dotenv import load_dotenv
from config import Config

# Load environment variables
load_dotenv()

# MongoDB connection
MONGODB_URI = Config.MONGODB_URI
DB_NAME = Config.DB_NAME

def add_sample_data():
    """Add sample car data to the database"""
    
    try:
        # Connect to MongoDB
        client = MongoClient(MONGODB_URI)
        db = client[DB_NAME]
        cars_collection = db.cars
        
        # Sample car data
        sample_cars = [
            {
                'brand': 'Toyota',
                'model': 'Camry',
                'year': 2023,
                'price': 28000,
                'color': 'Silver',
                'mileage': 15000,
                'fuel_type': 'Petrol',
                'transmission': 'Automatic',
                'engine_capacity': 2.5,
                'features': ['GPS Navigation', 'Bluetooth', 'Backup Camera', 'Leather Seats'],
                'status': 'Available'
            },
            {
                'brand': 'Honda',
                'model': 'Civic',
                'year': 2022,
                'price': 25000,
                'color': 'Blue',
                'mileage': 22000,
                'fuel_type': 'Petrol',
                'transmission': 'Manual',
                'engine_capacity': 1.5,
                'features': ['Apple CarPlay', 'Android Auto', 'Sunroof'],
                'status': 'Available'
            },
            {
                'brand': 'BMW',
                'model': 'X5',
                'year': 2023,
                'price': 65000,
                'color': 'Black',
                'mileage': 8000,
                'fuel_type': 'Petrol',
                'transmission': 'Automatic',
                'engine_capacity': 3.0,
                'features': ['Premium Sound System', 'Heated Seats', 'Panoramic Sunroof', 'Parking Assist'],
                'status': 'Reserved'
            },
            {
                'brand': 'Tesla',
                'model': 'Model 3',
                'year': 2023,
                'price': 45000,
                'color': 'White',
                'mileage': 5000,
                'fuel_type': 'Electric',
                'transmission': 'Automatic',
                'engine_capacity': None,
                'features': ['Autopilot', 'Supercharging', 'Premium Interior', 'Over-the-Air Updates'],
                'status': 'Available'
            },
            {
                'brand': 'Mercedes-Benz',
                'model': 'C-Class',
                'year': 2022,
                'price': 42000,
                'color': 'Red',
                'mileage': 18000,
                'fuel_type': 'Petrol',
                'transmission': 'Automatic',
                'engine_capacity': 2.0,
                'features': ['MBUX System', 'Ambient Lighting', 'Wireless Charging'],
                'status': 'Sold'
            },
            {
                'brand': 'Audi',
                'model': 'A4',
                'year': 2023,
                'price': 38000,
                'color': 'Gray',
                'mileage': 12000,
                'fuel_type': 'Petrol',
                'transmission': 'Automatic',
                'engine_capacity': 2.0,
                'features': ['Virtual Cockpit', 'Bang & Olufsen Audio', 'Quattro AWD'],
                'status': 'Available'
            },
            {
                'brand': 'Ford',
                'model': 'Mustang',
                'year': 2023,
                'price': 35000,
                'color': 'Yellow',
                'mileage': 3000,
                'fuel_type': 'Petrol',
                'transmission': 'Manual',
                'engine_capacity': 5.0,
                'features': ['V8 Engine', 'Performance Package', 'Recaro Seats'],
                'status': 'Available'
            },
            {
                'brand': 'Nissan',
                'model': 'Altima',
                'year': 2022,
                'price': 26000,
                'color': 'Green',
                'mileage': 25000,
                'fuel_type': 'Petrol',
                'transmission': 'CVT',
                'engine_capacity': 2.5,
                'features': ['ProPILOT Assist', 'Bose Audio', 'Remote Start'],
                'status': 'Available'
            },
            {
                'brand': 'Hyundai',
                'model': 'Elantra',
                'year': 2023,
                'price': 22000,
                'color': 'Orange',
                'mileage': 7000,
                'fuel_type': 'Petrol',
                'transmission': 'Automatic',
                'engine_capacity': 2.0,
                'features': ['SmartSense Safety', 'Wireless Apple CarPlay', 'Heated Seats'],
                'status': 'Available'
            },
            {
                'brand': 'Chevrolet',
                'model': 'Corvette',
                'year': 2023,
                'price': 75000,
                'color': 'Red',
                'mileage': 2000,
                'fuel_type': 'Petrol',
                'transmission': 'Automatic',
                'engine_capacity': 6.2,
                'features': ['LT2 V8 Engine', 'Magnetic Ride Control', 'Carbon Fiber Package'],
                'status': 'Reserved'
            }
        ]
        
        # Clear existing data (optional - remove this line if you want to keep existing data)
        cars_collection.delete_many({})
        print("Cleared existing car data.")
        
        # Insert sample data
        result = cars_collection.insert_many(sample_cars)
        print(f"Successfully added {len(result.inserted_ids)} sample cars to the database!")
        
        # Display added cars
        print("\nAdded cars:")
        for i, car in enumerate(sample_cars, 1):
            print(f"{i}. {car['brand']} {car['model']} ({car['year']}) - ${car['price']:,}")
        
        print(f"\nDatabase: {DB_NAME}")
        print(f"Collection: cars")
        print(f"Total cars in database: {cars_collection.count_documents({})}")
        
    except Exception as e:
        print(f"Error adding sample data: {e}")
        print("\nMake sure:")
        print("1. MongoDB is running")
        print("2. Your connection string in config.py is correct")
        print("3. You have the required permissions")
    
    finally:
        if 'client' in locals():
            client.close()

if __name__ == "__main__":
    print("Car Showroom Management System - Sample Data Script")
    print("=" * 50)
    
    response = input("This will clear existing data and add sample cars. Continue? (y/n): ")
    if response.lower() in ['y', 'yes']:
        add_sample_data()
    else:
        print("Operation cancelled.")
