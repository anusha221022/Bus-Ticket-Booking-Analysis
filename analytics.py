import os
import json
from datetime import datetime
from collections import Counter

def load_bookings_data():
    """Load bookings data from file"""
    try:
        if os.path.exists('data/bookings.json'):
            with open('data/bookings.json', 'r') as f:
                return json.load(f)
        return []
    except Exception as e:
        print(f"Error loading bookings data: {e}")
        return []

def get_analytics_data():
    """Generate analytics data without Apache Spark for simplicity"""
    bookings = load_bookings_data()
    
    # Filter only confirmed bookings
    confirmed_bookings = [b for b in bookings if b.get('status') == 'confirmed']
    
    if not confirmed_bookings:
        return {
            "total_bookings": 0,
            "total_revenue": 0,
            "total_seats_booked": 0,
            "average_booking_value": 0,
            "popular_routes": [],
            "booking_trends": [],
            "city_analytics": []
        }
    
    # Calculate basic metrics
    total_bookings = len(confirmed_bookings)
    total_revenue = sum(b.get('total_price', 0) for b in confirmed_bookings)
    total_seats = sum(b.get('seats', 0) for b in confirmed_bookings)
    avg_booking_value = total_revenue / total_bookings if total_bookings > 0 else 0
    
    # Popular routes
    route_counter = Counter()
    for booking in confirmed_bookings:
        route = f"{booking.get('from_city', '')} → {booking.get('to_city', '')}"
        route_counter[route] += 1
    
    popular_routes = [
        {"route": route, "bookings": count}
        for route, count in route_counter.most_common(10)
    ]
    
    # Booking trends (by date)
    date_counter = Counter()
    date_revenue = {}
    
    for booking in confirmed_bookings:
        date_str = booking.get('booking_date', '')[:10]  # Extract date part
        date_counter[date_str] += 1
        if date_str in date_revenue:
            date_revenue[date_str] += booking.get('total_price', 0)
        else:
            date_revenue[date_str] = booking.get('total_price', 0)
    
    booking_trends = [
        {
            "date": date,
            "bookings": count,
            "revenue": round(date_revenue[date], 2)
        }
        for date, count in sorted(date_counter.items())
    ]
    
    # City analytics
    departure_cities = Counter()
    arrival_cities = Counter()
    
    for booking in confirmed_bookings:
        departure_cities[booking.get('from_city', '')] += 1
        arrival_cities[booking.get('to_city', '')] += 1
    
    # Combine for total bookings per city
    all_cities = Counter()
    for city in departure_cities:
        all_cities[city] += departure_cities[city]
    for city in arrival_cities:
        all_cities[city] += arrival_cities[city]
    
    city_analytics = [
        {
            "city": city,
            "departures": departure_cities[city],
            "arrivals": arrival_cities[city],
            "total_bookings": all_cities[city]
        }
        for city in all_cities
    ]
    
    # Sort by total bookings
    city_analytics.sort(key=lambda x: x['total_bookings'], reverse=True)
    
    return {
        "total_bookings": total_bookings,
        "total_revenue": round(total_revenue, 2),
        "total_seats_booked": total_seats,
        "average_booking_value": round(avg_booking_value, 2),
        "popular_routes": popular_routes,
        "booking_trends": booking_trends[:10],  # Last 10 dates
        "city_analytics": city_analytics[:10]  # Top 10 cities
    }

if __name__ == "__main__":
    # Test the analytics function
    analytics = get_analytics_data()
    print(json.dumps(analytics, indent=2))
