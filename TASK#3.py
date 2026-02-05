<<<<<<<<<<<<<<<<<<<<<<<<<< GEOLOCATION TRACKER >>>>>>>>>>>>>>>>>>

import requests

def get_ip_location():
    response = requests.get("https://ipinfo.io/json")
    data = response.json()

    ip = data.get("ip", "Unknown")
    city = data.get("city", "Unknown")
    region = data.get("region", "Unknown")
    country = data.get("country", "Unknown")
    location = data.get("loc", "Unknown")

    print("IP Address :", ip)
    print("Location   :", f"{city}, {region}, {country}")
    print("Coordinates:", location)

if __name__ == "__main__":
    get_ip_location()


<<<<<<<<<<<<<<<<<<< output >>>>>>>>>>>>>>>>>>>>>>>>>>>
IP Address: 192.250.64.78
Location: ****,***,****
Latitude: 19.9716
Longitude: 47.5946
