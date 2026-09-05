from extract import fetch_weather_data
from transform import clean_weather_data
from load import save_to_postgres


def run_pipeline():
    LAT = 52.52
    LON = 13.41

    # Phase 1: Extract data from API
    data = fetch_weather_data(LAT, LON)

    # Phase 2: Clean and shape the data into a DataFrame
    data_frame = clean_weather_data(data)

    # Phase 3: Upsert into PostgreSQL
    save_to_postgres(data_frame)


if __name__ == "__main__":
    run_pipeline()