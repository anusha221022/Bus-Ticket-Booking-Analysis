from flask import Flask, jsonify, request
from flask_cors import CORS
import os
import json
from datetime import datetime
import uuid
from analytics import get_analytics_data

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Spark initialization removed for simplicity on Windows

# Sample data for buses
buses_data = [
    {"bus_id": "B001", "bus_name": "Express Shuttle", "from_city": "New York", "to_city": "Los Angeles", "departure_time": "08:00 AM", "available_seats": 45, "price": 120, "rating": 4.5},
    {"bus_id": "B002", "bus_name": "Luxury Coach", "from_city": "Chicago", "to_city": "Houston", "departure_time": "10:30 AM", "available_seats": 32, "price": 95, "rating": 4.2},
    {"bus_id": "B003", "bus_name": "Budget Express", "from_city": "Phoenix", "to_city": "Philadelphia", "departure_time": "02:15 PM", "available_seats": 50, "price": 75, "rating": 3.8},
    {"bus_id": "B004", "bus_name": "Premium Lines", "from_city": "San Antonio", "to_city": "San Diego", "departure_time": "05:45 PM", "available_seats": 28, "price": 110, "rating": 4.7},
    {"bus_id": "B005", "bus_name": "City Connect", "from_city": "Dallas", "to_city": "San Jose", "departure_time": "07:20 AM", "available_seats": 36, "price": 85, "rating": 4.0},
    {"bus_id": "B006", "bus_name": "Coastal Cruiser", "from_city": "New York", "to_city": "Chicago", "departure_time": "09:00 AM", "available_seats": 42, "price": 90, "rating": 4.3},
    {"bus_id": "B007", "bus_name": "Mountain View", "from_city": "Los Angeles", "to_city": "Houston", "departure_time": "11:30 AM", "available_seats": 38, "price": 105, "rating": 4.1},
    {"bus_id": "B008", "bus_name": "Sunset Express", "from_city": "Philadelphia", "to_city": "Phoenix", "departure_time": "03:00 PM", "available_seats": 44, "price": 98, "rating": 4.4}
]

# Helper functions
def load_bookings():
    """Load bookings from file or return empty list"""
    try:
        if os.path.exists('data/bookings.json'):
            with open('data/bookings.json', 'r') as f:
                return json.load(f)
        return []
    except Exception as e:
        print(f"Error loading bookings: {e}")
        return []

def save_bookings(bookings):
    """Save bookings to file"""
    try:
        os.makedirs('data', exist_ok=True)
        with open('data/bookings.json', 'w') as f:
            json.dump(bookings, f, indent=2)
    except Exception as e:
        print(f"Error saving bookings: {e}")

@app.route('/')
def home():
    return jsonify({"message": "Bus Ticket Booking API with Apache Spark Analytics"})

@app.route('/api/buses/search')
def search_buses():
    """Search for available buses"""
    from_city = request.args.get('from')
    to_city = request.args.get('to')
    date = request.args.get('date')
    
    # Filter buses based on search criteria
    filtered_buses = buses_data
    
    if from_city:
        filtered_buses = [bus for bus in filtered_buses if bus['from_city'].lower() == from_city.lower()]
        
    if to_city:
        filtered_buses = [bus for bus in filtered_buses if bus['to_city'].lower() == to_city.lower()]
    
    return jsonify({"buses": filtered_buses})

@app.route('/api/bookings', methods=['POST'])
def create_booking():
    """Create a new booking"""
    data = request.get_json()
    
    # Validate required fields
    required_fields = ['bus_id', 'passenger_name', 'passenger_email', 'passenger_phone', 'seats', 'from_city', 'to_city', 'travel_date']
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing required field: {field}"}), 400
    
    # Find the bus
    bus = next((b for b in buses_data if b['bus_id'] == data['bus_id']), None)
    if not bus:
        return jsonify({"error": "Bus not found"}), 404
    
    # Check seat availability
    if int(data['seats']) > bus['available_seats']:
        return jsonify({"error": "Not enough seats available"}), 400
    
    # Load existing bookings
    bookings = load_bookings()
    
    # Create new booking
    booking = {
        "booking_id": str(uuid.uuid4())[:8],
        "bus_id": data['bus_id'],
        "passenger_name": data['passenger_name'],
        "passenger_email": data['passenger_email'],
        "passenger_phone": data['passenger_phone'],
        "seats": int(data['seats']),
        "from_city": data['from_city'],
        "to_city": data['to_city'],
        "travel_date": data['travel_date'],
        "total_price": bus['price'] * int(data['seats']),
        "booking_date": datetime.now().isoformat(),
        "status": "confirmed"
    }
    
    # Add booking to list and save
    bookings.append(booking)
    save_bookings(bookings)
    
    return jsonify(booking), 201

@app.route('/api/bookings')
def get_bookings():
    """Get all bookings"""
    bookings = load_bookings()
    return jsonify({"bookings": bookings})

@app.route('/api/bookings/<booking_id>', methods=['DELETE'])
def cancel_booking(booking_id):
    """Cancel a booking"""
    bookings = load_bookings()
    
    # Find the booking
    booking = next((b for b in bookings if b['booking_id'] == booking_id), None)
    if not booking:
        return jsonify({"error": "Booking not found"}), 404
    
    # Update status to cancelled
    booking['status'] = 'cancelled'
    
    # Save updated bookings
    save_bookings(bookings)
    
    return jsonify({"message": "Booking cancelled successfully"})

@app.route('/api/analytics')
def get_analytics():
    """Get analytics data powered by Apache Spark"""
    try:
        analytics_data = get_analytics_data()
        return jsonify(analytics_data)
    except Exception as e:
        print(f"Error generating analytics: {e}")
        return jsonify({"error": "Failed to generate analytics"}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
