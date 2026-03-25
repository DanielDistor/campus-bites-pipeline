# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Local PostgreSQL database pipeline for analyzing campus food delivery order data (1,132 rows). The database runs in Docker; data is loaded via a Python script.

## Database

- **Engine:** PostgreSQL 16 (Docker)
- **Database name:** `campus_bites`
- **Host:** `localhost:5432`
- **User:** `postgres` / **Password:** `postgres`
- **Table:** `orders`

Start the database:
```bash
docker compose up -d
```

Stop the database (keep data):
```bash
docker compose down
```

Reset everything (wipe data):
```bash
docker compose down -v
```

Connect via psql:
```bash
docker compose exec db psql -U postgres -d campus_bites
```

## Python Environment

- **Python:** 3.12
- **Virtual environment:** `.venv/`
- **Dependencies:** `psycopg2-binary==2.9.11`

Set up:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Data Loading

Data is loaded with a Python script — there is no `init.sql`. The script drops and recreates the `orders` table on every run.

```bash
source .venv/bin/activate
python load_data.py
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## Schema

| Column | Type |
|---|---|
| order_id | INTEGER |
| order_date | DATE |
| order_time | TIME |
| customer_segment | TEXT |
| order_value | NUMERIC(10,2) |
| cuisine_type | TEXT |
| delivery_time_mins | INTEGER |
| promo_code_used | BOOLEAN |
| is_reorder | BOOLEAN |

`promo_code_used` and `is_reorder` are stored as BOOLEAN (`Yes` → `true`, `No` → `false`).
