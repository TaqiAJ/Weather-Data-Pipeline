from extract import fetch_weather_data
from transform import clean_weather_data
from load import save_to_sqlite
from new_load import save_to_postgres

def run_pipeline():
    LAT = 52.52
    LON = 13.41

    #Phase 1: Extract data from API
    data = fetch_weather_data(LAT, LON)

    #Phase 2: Load data into pandas DataFrame
    data_frame = clean_weather_data(data)

    #Phase 3: Turn the data frame into a SQL database
    save_to_postgres(data_frame)

run_pipeline()
