"""
SQL for creating tables. Plain string constants only — importing this
module must never execute anything against the database. Execution
happens in load.py, where the engine and connection live.
"""

from sqlalchemy import text

CREATE_HOURLY_FORECAST_TABLE = text("""
    CREATE TABLE IF NOT EXISTS hourly_forecast (
        time TIMESTAMPTZ PRIMARY KEY,
        temp_celsius NUMERIC(4,1) NOT NULL,
        temp_fahrenheit NUMERIC(4,1) NOT NULL,
        humidity_pct INT NOT NULL
    )
""")