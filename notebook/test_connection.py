from sqlalchemy import create_engine, text
from env_var import ENGINE_CONNECT_KEY

engine = create_engine(ENGINE_CONNECT_KEY)

with engine.connect() as conn:
    result = conn.execute(text("SELECT 1"))
    print(result.fetchone())