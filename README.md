# Campus Bites Pipeline

Local PostgreSQL database for analyzing campus food delivery order data.

## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- Python 3.x

## Setup

1. Clone the repo:
   ```bash
   git clone <repo-url>
   cd campus-bites-pipeline
   ```

2. Start the database:
   ```bash
   docker compose up -d
   ```

3. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install psycopg2-binary
   ```

5. Load the data:
   ```bash
   python load_data.py
   ```

## Connect and Query

```bash
docker compose exec db psql -U postgres -d campus_bites
```

Example queries:
```sql
SELECT * FROM orders LIMIT 10;
SELECT cuisine_type, COUNT(*) FROM orders GROUP BY cuisine_type ORDER BY count DESC;
```

## Stop the Database

```bash
# Stop but keep data
docker compose down

# Stop and delete all data (resets everything)
docker compose down -v
```

## Schema

| Column | Type |
|---|---|
| order_id | INTEGER |
| order_date | DATE |
| order_time | TIME |
| customer_segment | TEXT |
| order_value | NUMERIC |
| cuisine_type | TEXT |
| delivery_time_mins | INTEGER |
| promo_code_used | BOOLEAN |
| is_reorder | BOOLEAN |
