import os
import psycopg2
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()


def test_connection():
    db_url = os.getenv("DATABASE_URL")

    if not db_url:
        print("❌ Error: DATABASE_URL not found in .env file")
        return

    try:
        # Connect to the database
        conn = psycopg2.connect(db_url)
        cur = conn.cursor()

        # Execute a simple query
        cur.execute("SELECT version();")
        db_version = cur.fetchone()

        print("✅ Success! Connected to PostgreSQL/NeonDB")
        print(f"Database Version: {db_version[0]}")

        cur.close()
        conn.close()

    except Exception as e:
        print(f"❌ Connection failed: {e}")


if __name__ == "__main__":
    test_connection()
