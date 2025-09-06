#!/usr/bin/env python3
"""
Test MongoDB connection script
"""

from pymongo import MongoClient
from config import Config

def test_mongodb_connection():
    """Test MongoDB connection"""
    print("Testing MongoDB connection...")
    print(f"URI: {Config.MONGODB_URI}")
    print(f"Database: {Config.DB_NAME}")
    
    try:
        # Test connection
        client = MongoClient(Config.MONGODB_URI, serverSelectionTimeoutMS=5000)
        
        # Test server selection
        client.server_info()
        print("✅ Successfully connected to MongoDB!")
        
        # Test database access
        db = client[Config.DB_NAME]
        collections = db.list_collection_names()
        print(f"✅ Database '{Config.DB_NAME}' is accessible")
        print(f"Collections: {collections}")
        
        # Test cars collection
        cars_collection = db.cars
        count = cars_collection.count_documents({})
        print(f"✅ Cars collection has {count} documents")
        
        client.close()
        return True
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False

if __name__ == "__main__":
    test_mongodb_connection()
