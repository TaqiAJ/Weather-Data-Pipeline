import pandas as pd
import sqlite3
import requests

def clean_weather_data(raw_hourly: dict) -> pd.DataFrame:
    df = pd.DataFrame(raw_hourly)

    #Convert to datetime object instead of ISO time strings
    df["time"] = pd.to_datetime(df["time"])

    #Convert from Celsius to Fahrenheit
    df["temp_fahrenheit"] = (df["temperature_2m"] * 9/5) + 32

    #Rename columns
    df = df.rename(columns={
        "temperature_2m": "temp_celsius",
        "relative_humidity_2m": "humidity_pct"
    })

    df = df[["time", "temp_celsius", "temp_fahrenheit", "humidity_pct"]]

    return df


# Local test block
if __name__ == "__main__":
    # Mock data to test transform independently
    sample_data = {
        "time": ["2026-08-25T00:00", "2026-08-25T01:00"],
        "temperature_2m": [20.5, 19.8],
        "relative_humidity_2m": [65, 70]
    }
    
    cleaned_df = clean_weather_data(sample_data)
    print("Transform Successful! Here is the cleaned preview:")
    print(cleaned_df)
    print("\nData Types:")
    print(cleaned_df.dtypes)