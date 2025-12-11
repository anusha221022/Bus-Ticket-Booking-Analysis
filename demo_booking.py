import requests
import json

def demo_complete_booking():
    base_url = "http://localhost:5000"
    
    # Step 1: Search for buses
    print("Step 1: Searching for buses from New York to Los Angeles...")
    response = requests.get(f"{base_url}/api/buses/search?from=New York&to=Los Angeles")
    buses = response.json()
    print(f"Found {len(buses.get('buses', []))} buses")
    
    if not buses.get('buses'):
        print("No buses found!")
        return
    
    # Get the first bus
    bus = buses['buses'][0]
    print(f"Selected bus: {bus['bus_name']} (ID: {bus['bus_id']})")
    print()
    
    # Step 2: Create a booking
    print("Step 2: Creating a booking...")
    booking_data = {
        "bus_id": bus['bus_id'],
        "passenger_name": "John Doe",
        "passenger_email": "john.doe@example.com",
        "passenger_phone": "123-456-7890",
        "seats": 2,
        "from_city": "New York",
        "to_city": "Los Angeles",
        "travel_date": "2025-12-25"
    }
    
    response = requests.post(f"{base_url}/api/bookings", json=booking_data)
    
    if response.status_code == 201:
        booking = response.json()
        print(f"Booking created successfully! Booking ID: {booking['booking_id']}")
        print(f"Total price: ${booking['total_price']}")
        print()
        
        # Step 3: View bookings
        print("Step 3: Viewing all bookings...")
        response = requests.get(f"{base_url}/api/bookings")
        bookings = response.json()
        print(f"Total bookings: {len(bookings.get('bookings', []))}")
        print()
        
        # Step 4: View analytics
        print("Step 4: Viewing analytics...")
        response = requests.get(f"{base_url}/api/analytics")
        analytics = response.json()
        print(f"Total bookings: {analytics.get('total_bookings', 0)}")
        print(f"Total revenue: ${analytics.get('total_revenue', 0)}")
        print(f"Total seats booked: {analytics.get('total_seats_booked', 0)}")
        print()
        
        if analytics.get('popular_routes'):
            print("Popular routes:")
            for route in analytics['popular_routes'][:3]:
                print(f"  {route['route']}: {route['bookings']} bookings")
        
        print("\nDemo completed successfully!")
    else:
        print(f"Failed to create booking: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    demo_complete_booking()
