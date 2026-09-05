import sqlite3
import pandas as pd
import sqlalchemy as sa

def save_to_sqlite(df: pd.DataFrame, db_name: str = "weather_data.db", table_name: str = "hourly_forecast"):

    conn = sqlite3.connect(db_name)

    df.to_sql(name = table_name, con = conn, if_exists = "append", index = False)

    conn.close()
    print(f"Successfully saved {len(df)} rows to '{table_name}' table in '{db_name}'.")


if __name__ == "__main__":
    # Create sample DataFrame to test load module independently
    sample_df = pd.DataFrame({
        "time": ["2026-08-25 00:00:00"],
        "temp_celsius": [20.5],
        "temp_fahrenheit": [68.9],
        "humidity_pct": [65]
    })
    
    save_to_sqlite(sample_df)