import pandas as pd
import json
import psycopg2
import psycopg2.extras
import os
from dotenv import load_dotenv

load_dotenv()


def load_sales():
    print("🚀 Loading Sales Data...")
    conn = psycopg2.connect(os.getenv("DATABASE_URL"))
    cur = conn.cursor()

    # Read CSV in chunks (Standard practice for large files)
    chunk_size = 5000
    for chunk in pd.read_csv("sales_data.csv", chunksize=chunk_size):
        values = chunk.values.tolist()

        query = """
            INSERT INTO sales (transaction_id, transaction_date, product, region, amount, quantity)
            VALUES %s
            ON CONFLICT (transaction_id) DO NOTHING
        """
        psycopg2.extras.execute_values(cur, query, values)
        conn.commit()
        print(f"   Saved {len(values)} rows...")

    print("✅ Sales Data Loaded.")
    cur.close()
    conn.close()


def load_logs():
    print("🚀 Loading Log Data...")
    conn = psycopg2.connect(os.getenv("DATABASE_URL"))
    cur = conn.cursor()

    with open("app_logs.json") as f:
        data = json.load(f)

    # Transform: Prepare list of tuples
    insert_list = []
    for entry in data:
        insert_list.append(
            (
                entry["log_id"],
                entry["timestamp"],
                entry["level"],
                json.dumps(
                    entry["details"]
                ),  # Dump the dict as a JSON string for JSONB column
            )
        )

        # Batch insert every 5000
        if len(insert_list) >= 5000:
            psycopg2.extras.execute_values(
                cur,
                "INSERT INTO app_logs (log_id, timestamp, level, raw_data) VALUES %s",
                insert_list,
            )
            conn.commit()
            insert_list = []

    # Insert remaining
    if insert_list:
        psycopg2.extras.execute_values(
            cur,
            "INSERT INTO app_logs (log_id, timestamp, level, raw_data) VALUES %s",
            insert_list,
        )
        conn.commit()

    print("✅ Log Data Loaded.")
    cur.close()
    conn.close()


if __name__ == "__main__":
    load_sales()
    load_logs()
