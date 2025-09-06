import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # MongoDB Atlas Connection String
    # Replace with your actual MongoDB Atlas connection string
    MONGODB_URI = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/')
    
    # Database Name
    DB_NAME = os.getenv('DB_NAME', 'car_showroom')
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here')
    DEBUG = True
