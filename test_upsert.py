"""
upsert = UPdate + inSERT
This script demonstrates how to perform an upsert operation using SQLAlchemy with PostgreSQL.
so that in case of a conflict on the primary key (time), the existing row will be updated with the new values.
"""

from sqlalchemy import create_engine, text

engine = create_engine("postgresql+psycopg2://taqi:taqi123@localhost:5432/weather_db")

sample_row = {
    "time": "2026-09-05 12:00:00",
    "temp_celsius": 22.5,
    "temp_fahrenheit": 72.5,
    "humidity_pct": 55
}

statement = text("""
    INSERT INTO hourly_forecast (time, temp_celsius, temp_fahrenheit, humidity_pct)
    VALUES (:time, :temp_celsius, :temp_fahrenheit, :humidity_pct)
    ON CONFLICT (time) DO UPDATE SET
        temp_celsius = EXCLUDED.temp_celsius,
        temp_fahrenheit = EXCLUDED.temp_fahrenheit,
        humidity_pct = EXCLUDED.humidity_pct

    """
    )



with engine.begin() as conn:
    conn.execute(statement, sample_row)

print("Upsert successful.")
