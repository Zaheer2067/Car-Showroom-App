#!/usr/bin/env python3
"""
Setup script for Car Showroom Management System
This script helps you configure the application and install dependencies.
"""

import os
import subprocess
import sys

def install_requirements():
    """Install required Python packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False

def create_env_file():
    """Create .env file with MongoDB configuration"""
    env_content = """# MongoDB Atlas Connection String
# Replace with your actual MongoDB Atlas connection string
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/car_showroom?retryWrites=true&w=majority

# Database Name
DB_NAME=car_showroom

# Flask Secret Key (change this in production)
SECRET_KEY=your-secret-key-here
"""
    
    if not os.path.exists('.env'):
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✅ Created .env file")
        print("⚠️  Please update the MONGODB_URI in .env with your actual MongoDB Atlas connection string")
    else:
        print("ℹ️  .env file already exists")

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print(f"❌ Python 3.7+ required. Current version: {version.major}.{version.minor}")
        return False
    else:
        print(f"✅ Python version {version.major}.{version.minor}.{version.micro} is compatible")
        return True

def main():
    """Main setup function"""
    print("🚗 Car Showroom Management System Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Install requirements
    if not install_requirements():
        return
    
    # Create .env file
    create_env_file()
    
    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Update the MONGODB_URI in .env with your MongoDB Atlas connection string")
    print("2. Run: python app.py")
    print("3. Open: http://localhost:5000")
    print("4. (Optional) Run: python sample_data.py to add sample data")
    
    print("\n📚 For detailed instructions, see README.md")

if __name__ == "__main__":
    main()
