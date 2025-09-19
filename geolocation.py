from geopy.geocoders import Nominatim
import requests

def print_current_location():
    try:
        # Get your public IP address
        ip = requests.get('https://api.ipify.org').text

        # Use an IP geolocation API to get location info
        response = requests.get(f'https://ipinfo.io/{ip}/json')
        data = response.json()
        loc = data.get('loc')  # format: "lat,long"

        if loc:
            latitude, longitude = loc.split(',')
            print(f"Latitude: {latitude}")
            print(f"Longitude: {longitude}")

            # Optional: get address info from coordinates
            geolocator = Nominatim(user_agent="geoapiExercises")
            location = geolocator.reverse(f"{latitude}, {longitude}")
            print(f"Address: {location.address}")
        else:
            print("Could not retrieve location data.")

    except Exception as e:
        print("Error:", e)

# Call the function
print_current_location()
