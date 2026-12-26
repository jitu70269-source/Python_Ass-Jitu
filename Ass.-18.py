import requests

city = input("Enter city name: ")

url = f"https://wttr.in/{city}?format=j1"

try:
    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    weather = data["current_condition"][0]

    temperature = weather["temp_C"]
    humidity = weather["humidity"]
    condition = weather["weatherDesc"][0]["value"]
    wind = weather["windspeedKmph"]

    print("\n--- WEATHER REPORT ---")
    print("City:", city)
    print("Temperature:", temperature, "°C")
    print("Weather:", condition)
    print("Humidity:", humidity, "%")
    print("Wind Speed:", wind, "km/h")

except requests.exceptions.RequestException:
    print("Unable to connect to weather service.")

except (KeyError, IndexError):
    print("Weather data not available.")

print("\nWeather Report Generated Successfully!")