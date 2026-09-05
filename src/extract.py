import requests


def fetch_weather_data(latitude: float, longitude: float) -> dict:
    """Fetch hourly temperature and humidity forecast from Open-Meteo."""
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m,relative_humidity_2m"
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:
        raw_data = response.json()
        return raw_data["hourly"]
    else:
        raise RuntimeError(f"Failed GET request with status code: {response.status_code}")


# Optional test block (only runs if you execute extract.py directly)
if __name__ == "__main__":
    test_data = fetch_weather_data(52.52, 13.41)
    print("Extract successful! Sample keys in hourly data:")
    print(test_data.keys())