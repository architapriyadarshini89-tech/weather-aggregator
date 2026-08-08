import urllib.request
import json

# City coordinates
cities = {
    "Bhubaneswar": (20.2961, 85.8245),
    "Delhi": (28.6139, 77.2090),
    "Mumbai": (19.0760, 72.8777),
    "Kolkata": (22.5726, 88.3639),
    "Bangalore": (12.9716, 77.5946)
}


def get_weather(city, latitude, longitude):

    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        "&current=temperature_2m,relative_humidity_2m,"
        "wind_speed_10m"
    )

    try:
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())

        current = data["current"]

        temperature = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        wind = current["wind_speed_10m"]

        print(f"\n{city}")
        print("----------------------")
        print(f"Temperature : {temperature} °C")
        print(f"Humidity    : {humidity}%")
        print(f"Wind Speed  : {wind} km/h")

    except Exception:
        print(f"\nCould not get weather for {city}")


# Main program
print("==============================")
print("      WEATHER AGGREGATOR")
print("==============================")

print("\nFetching weather information...\n")

for city, coordinates in cities.items():
    latitude, longitude = coordinates
    get_weather(city, latitude, longitude)

print("\n==============================")
print("       UPDATE COMPLETE")
print("==============================")