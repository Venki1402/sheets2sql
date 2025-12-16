import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


def execute_sql_file(cursor, filename):
    print(f"📄 Running {filename}...")
    with open(filename, "r") as f:
        sql = f.read()
        cursor.execute(sql)


def init_db():
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        print("❌ Error: DATABASE_URL not found.")
        return

    try:
        conn = psycopg2.connect(db_url)
        cur = conn.cursor()

        # 1. Run Schema (Create Tables)
        execute_sql_file(cur, "sql/schema.sql")

        # 2. Run Seed (Insert Departments)
        execute_sql_file(cur, "sql/seed.sql")

        conn.commit()
        print("✅ Database initialized successfully!")

        # Verify tables created
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public';
        """)
        tables = cur.fetchall()
        print(f"📊 Tables found in DB: {[t[0] for t in tables]}")

        cur.close()
        conn.close()

    except Exception as e:
        print(f"❌ Error initializing DB: {e}")


if __name__ == "__main__":
    init_db()
