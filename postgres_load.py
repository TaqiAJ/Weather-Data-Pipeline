from sqlalchemy import create_engine, text
import pandas as pd
from env_var import ENGINE_CONNECT_KEY
from create_table import create_query
from test_upsert import statement 

engine = create_engine (ENGINE_CONNECT_KEY)
query = create_query
upsert_query = statement

def save_to_postgres (df: pd.DataFrame, table_name: str = "hourly_forcast"):
    create_stmt = query

    upsert_stmt = upsert_query

    records = df.to_dict(orient="records")

    with engine.begin() as conn:
        conn.execute(create_stmt)
        for record in records:
            conn.execute(upsert_stmt, record)

    print(f"Successfully upserted {len(df)} rows to '{table_name}' table in PostgreSQL database.")

