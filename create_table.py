from sqlalchemy import create_engine, text

engine = create_engine("postgresql+psycopg2://taqi:taqi123@localhost:5432/weather_db")

create_query = text("""
CREATE TABLE IF NOT EXISTS hourly_forecast (
    time TIMESTAMPTZ PRIMARY KEY,
    temp_celsius NUMERIC(4,1) NOT NULL,
    temp_fahrenheit NUMERIC(4,1) NOT NULL,
    humidity_pct INT NOT NULL
    )"""
    )

with engine.begin() as conn:
    conn.execute(create_query)

print("Table created successfully in the PostgreSQL database.")