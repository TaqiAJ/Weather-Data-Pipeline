# Weather Pipeline

A small ETL pipeline: pulls hourly weather forecast data from the
[Open-Meteo API](https://open-meteo.com/), transforms it (unit conversion,
column renaming), and upserts it into a PostgreSQL database.

## Project structure

```
weather-pipeline/
├── .env.example        # template — copy to .env and fill in real values
├── docker-compose.yml   # spins up local Postgres
├── requirements.txt
└── src/
    ├── config.py        # loads settings from .env
    ├── extract.py        # pulls data from the Open-Meteo API
    ├── transform.py       # cleans/reshapes into a DataFrame
    ├── load.py           # upserts into PostgreSQL
    ├── main.py           # entrypoint — runs extract -> transform -> load
    └── db/
        ├── schema.py     # CREATE TABLE statement
        └── queries.py    # UPSERT statement
```

## Setup

1. Copy `.env.example` to `.env` and fill in your own values:
   ```bash
   cp .env.example .env
   ```

2. Start PostgreSQL:
   ```bash
   docker compose up -d
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the pipeline:
   ```bash
   cd src
   python main.py
   ```

## Notes

- The pipeline is idempotent: re-running it upserts on the `time` primary
  key instead of creating duplicate rows.
- Real credentials live only in `.env`, which is gitignored. Never commit
  real secrets — `.env.example` is the template that gets committed instead.
