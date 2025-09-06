# 🚗 Autosphere Car Decor

A professional car showroom management system built with Python Flask, MongoDB, and modern HTML/CSS/JavaScript.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)
![MongoDB](https://img.shields.io/badge/MongoDB-4.6.0-green.svg)
![HTML5](https://img.shields.io/badge/HTML5-E34F26-orange.svg)
![CSS3](https://img.shields.io/badge/CSS3-1572B6-blue.svg)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-yellow.svg)

## ✨ Features

- 🚀 **Full CRUD Operations** - Create, Read, Update, Delete cars
- 🎨 **Modern UI/UX** - Beautiful gradient design with smooth animations
- 📱 **Responsive Design** - Works perfectly on desktop, tablet, and mobile
- 🔄 **Real-time Updates** - Changes reflect immediately without page refresh
- 🗄️ **MongoDB Integration** - Robust database with Atlas and Compass support
- ✅ **Form Validation** - Client-side and server-side validation
- 🎯 **Professional Interface** - Clean, intuitive car inventory management

## Features

- ✅ **Create** new car entries with detailed information
- ✅ **Read** and display all cars in an attractive grid layout
- ✅ **Update** existing car information
- ✅ **Delete** cars from the inventory
- ✅ **Professional UI** with responsive design
- ✅ **MongoDB Integration** with Atlas and Compass support
- ✅ **Real-time updates** without page refresh

## 📸 Screenshots

### Main Interface
![Main Interface](https://via.placeholder.com/800x400/667eea/ffffff?text=Autosphere+Car+Decor+Main+Interface)

### Add/Edit Car Modal
![Add Car Modal](https://via.placeholder.com/600x500/764ba2/ffffff?text=Add+Edit+Car+Modal)

## 🚗 Car Information Fields

- **Brand and Model** - Car manufacturer and model name
- **Year and Price** - Manufacturing year and selling price
- **Color and Mileage** - Car color and odometer reading
- **Fuel Type** - Petrol, Diesel, Electric, or Hybrid
- **Transmission** - Manual, Automatic, or CVT
- **Engine Capacity** - Engine displacement in liters
- **Features** - GPS, Bluetooth, Sunroof, Leather Seats, etc.
- **Status** - Available, Sold, or Reserved

## Prerequisites

- Python 3.7 or higher
- MongoDB Atlas account (or local MongoDB installation)
- pip (Python package installer)

## 🚀 Quick Start

### Option 1: Easy Setup (Recommended)
```bash
# Clone the repository
git clone https://github.com/yourusername/autosphere-car-decor.git
cd autosphere-car-decor

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

### Option 2: Manual Setup
1. **Download** the project files
2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure MongoDB** (see MongoDB Setup below)
4. **Run the application:**
   ```bash
   python app.py
   ```

## 🗄️ MongoDB Setup

### Option 1: MongoDB Atlas (Cloud)
1. **Create account** at [mongodb.com/atlas](https://mongodb.com/atlas)
2. **Create a new cluster**
3. **Get your connection string**
4. **Update `config.py`** with your connection string

### Option 2: Local MongoDB
1. **Install MongoDB** locally
2. **Start MongoDB service**
3. **Use default connection**: `mongodb://localhost:27017/`

## Running the Application

1. **Start the Flask server:**
   ```bash
   python app.py
   ```

2. **Open your web browser and navigate to:**
   ```
   http://localhost:5000
   ```

## MongoDB Compass Integration

To connect MongoDB Compass to your Atlas cluster:

1. **Open MongoDB Compass**
2. **Click "New Connection"**
3. **Paste your Atlas connection string**
4. **Click "Connect"**
5. **Navigate to the `car_showroom` database**
6. **View the `cars` collection**

## API Endpoints

- `GET /api/cars` - Get all cars
- `POST /api/cars` - Add a new car
- `GET /api/cars/<id>` - Get a specific car
- `PUT /api/cars/<id>` - Update a car
- `DELETE /api/cars/<id>` - Delete a car

## Project Structure

```
Car_Showroom_App/
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── templates/
    └── index.html       # Frontend HTML file
```

## Usage

1. **Adding a Car:**
   - Click "Add New Car" button
   - Fill in the car details
   - Click "Save Car"

2. **Viewing Cars:**
   - All cars are displayed in a responsive grid
   - Each card shows key information
   - Status badges indicate availability

3. **Editing a Car:**
   - Click "Edit" button on any car card
   - Modify the information
   - Click "Save Car"

4. **Deleting a Car:**
   - Click "Delete" button on any car card
   - Confirm the deletion

## Features

- **Responsive Design:** Works on desktop, tablet, and mobile
- **Modern UI:** Professional gradient design with smooth animations
- **Real-time Updates:** Changes reflect immediately without page refresh
- **Form Validation:** Required fields and data type validation
- **Error Handling:** User-friendly error messages
- **Status Management:** Track car availability status

## Customization

You can easily customize the application by:

- Modifying the CSS styles in `templates/index.html`
- Adding new fields to the car model in `app.py`
- Changing the color scheme by updating the CSS variables
- Adding new API endpoints for additional functionality

## Troubleshooting

**Connection Issues:**
- Verify your MongoDB Atlas connection string
- Check if your IP address is whitelisted in Atlas
- Ensure your cluster is running

**Import Errors:**
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version compatibility

**Port Issues:**
- If port 5000 is busy, change the port in `app.py`:
  ```python
  app.run(debug=True, host='0.0.0.0', port=5001)
  ```

## Support

For issues or questions, please check:
1. MongoDB Atlas documentation
2. Flask documentation
3. Python error messages in the terminal

## License

This project is open source and available under the MIT License.
