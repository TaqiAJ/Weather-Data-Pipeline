"""
SQL for reading/writing data. Plain string constants only — same rule as
schema.py: importing this file must never touch the database. That's what
made test_upsert.py risky before (it executed on import). Keeping queries
as inert constants and doing all execution in load.py fixes that.
"""

from sqlalchemy import text

UPSERT_HOURLY_FORECAST = text("""
    INSERT INTO hourly_forecast (time, temp_celsius, temp_fahrenheit, humidity_pct)
    VALUES (:time, :temp_celsius, :temp_fahrenheit, :humidity_pct)
    ON CONFLICT (time) DO UPDATE SET
        temp_celsius = EXCLUDED.temp_celsius,
        temp_fahrenheit = EXCLUDED.temp_fahrenheit,
        humidity_pct = EXCLUDED.humidity_pct
""")