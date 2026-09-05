import pandas as pd
from sqlalchemy import create_engine

from config import DATABASE_URL
from db.schema import CREATE_HOURLY_FORECAST_TABLE
from db.queries import UPSERT_HOURLY_FORECAST

engine = create_engine(DATABASE_URL)


def save_to_postgres(df: pd.DataFrame, table_name: str = "hourly_forecast"):
    """Ensure the table exists, then upsert every row in df."""
    records = df.to_dict(orient="records")

    with engine.begin() as conn:
        conn.execute(CREATE_HOURLY_FORECAST_TABLE)
        for record in records:
            conn.execute(UPSERT_HOURLY_FORECAST, record)

    print(f"Successfully upserted {len(df)} rows into '{table_name}'.")