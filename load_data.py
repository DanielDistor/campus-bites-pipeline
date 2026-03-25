import csv
import psycopg2

# Database connection settings
DB = dict(host="localhost", port=5432, dbname="campus_bites", user="postgres", password="postgres")
CSV_PATH = "data/campus_bites_orders.csv"

# Connect to the database and open a cursor
conn = psycopg2.connect(**DB)
cur = conn.cursor()

# Drop the table if it exists and recreate it with the correct schema
cur.execute("""
    DROP TABLE IF EXISTS orders;
    CREATE TABLE orders (
        order_id           INTEGER,
        order_date         DATE,
        order_time         TIME,
        customer_segment   TEXT,
        order_value        NUMERIC(10, 2),
        cuisine_type       TEXT,
        delivery_time_mins INTEGER,
        promo_code_used    BOOLEAN,
        is_reorder         BOOLEAN
    );
""")

# Read the CSV and cast each field to the appropriate Python type
with open(CSV_PATH, newline="") as f:
    reader = csv.DictReader(f)
    rows = [
        (
            int(row["order_id"]),
            row["order_date"],
            row["order_time"],
            row["customer_segment"],
            float(row["order_value"]),
            row["cuisine_type"],
            int(row["delivery_time_mins"]),
            row["promo_code_used"] == "Yes",  # Convert "Yes"/"No" to True/False
            row["is_reorder"] == "Yes",
        )
        for row in reader
    ]

# Insert all rows into the orders table
cur.executemany("""
    INSERT INTO orders VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
""", rows)

# Commit the transaction and close the connection
conn.commit()
cur.close()
conn.close()

print(f"Loaded {len(rows)} rows into orders.")
