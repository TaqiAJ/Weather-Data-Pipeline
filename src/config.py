"""
Central place for configuration. Reads secrets/settings from environment
variables (populated from .env via python-dotenv) instead of hardcoding
them in source files. This is the file every other module should import
from — no other file should build a connection string on its own.
"""

import os
from dotenv import load_dotenv

# Loads variables from a .env file in the project root into the environment.
# Safe to call even if .env doesn't exist (e.g. in production where real
# environment variables are set another way).
load_dotenv()

POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
POSTGRES_DB = os.getenv("POSTGRES_DB")
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")

DATABASE_URL = (
    f"postgresql+psycopg2://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
    f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
)