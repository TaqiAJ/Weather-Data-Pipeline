from sqlalchemy import create_engine, text
from env_var import ENGINE_CONNECT_KEY

engine = create_engine(ENGINE_CONNECT_KEY)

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