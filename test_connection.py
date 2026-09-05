from sqlalchemy import create_engine, text

engine = create_engine("postgresql+psycopg2://taqi:taqi123@localhost:5432/weather_db")

with engine.connect() as conn:
    result = conn.execute(text("SELECT 1"))
    print(result.fetchone())