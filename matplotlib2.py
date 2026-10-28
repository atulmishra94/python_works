
import matplotlib.pyplot as plt
import requests

# Mumbai coordinates
latitude = 19.0760
longitude = 72.8777

# Open-Meteo weather forecast API
url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": latitude,
    "longitude": longitude,
    "daily": "temperature_2m_max,temperature_2m_min",
    "forecast_days": 7,
    "timezone": "Asia/Kolkata"
}

try:
    # Fetch weather data
    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()
    data = response.json()

    # Extract dates and temperatures
    daily_data = data["daily"]
    days = daily_data["time"]
    max_temps = daily_data["temperature_2m_max"]
    min_temps = daily_data["temperature_2m_min"]

    # Print the forecast data
    print("Mumbai Weekly Temperature Forecast")
    for day, maximum, minimum in zip(days, max_temps, min_temps):
        print(f"{day}: Max = {maximum}°C, Min = {minimum}°C")

    # Create the line chart
    plt.figure(figsize=(10, 5))

    plt.plot(
        days, max_temps,
        marker="o", color="red", label="Max Temp (°C)"
    )
    plt.plot(
        days, min_temps,
        marker="s", color="blue", label="Min Temp (°C)"
    )

    # Customize the chart
    plt.title("Mumbai Weekly Temperature Forecast (Min & Max)")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.xticks(rotation=45)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()

    # Display the graph
    plt.show()

except requests.exceptions.RequestException as error:
    print(f"Unable to fetch weather data: {error}")

except (KeyError, TypeError) as error:
    print(f"Unexpected weather API response: {error}")
