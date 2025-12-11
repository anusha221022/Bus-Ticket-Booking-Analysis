import requests
import json

# Test the backend API endpoints
def test_backend():
    base_url = "http://localhost:5000"
    
    # Test home endpoint
    print("Testing home endpoint...")
    response = requests.get(f"{base_url}/")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()
    
    # Test bus search
    print("Testing bus search...")
    response = requests.get(f"{base_url}/api/buses/search?from=New York&to=Los Angeles")
    print(f"Status: {response.status_code}")
    buses = response.json()
    print(f"Found {len(buses.get('buses', []))} buses")
    if buses.get('buses'):
        print(f"First bus: {buses['buses'][0]['bus_name']}")
    print()
    
    # Test analytics (should work even with no data)
    print("Testing analytics endpoint...")
    response = requests.get(f"{base_url}/api/analytics")
    print(f"Status: {response.status_code}")
    analytics = response.json()
    print(f"Total bookings: {analytics.get('total_bookings', 0)}")
    print(f"Total revenue: ${analytics.get('total_revenue', 0)}")
    print()

if __name__ == "__main__":
    test_backend()
