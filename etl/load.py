import psycopg2
import psycopg2.extras
import os


def load_to_postgres(df):
    print("📤 LOAD: Inserting into NeonDB...")

    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        print("❌ Error: DATABASE_URL not set.")
        return

    conn = psycopg2.connect(db_url)
    cur = conn.cursor()

    try:
        # 1. Get Department Map
        cur.execute("SELECT name, department_id FROM departments")
        dept_map = {row[0]: row[1] for row in cur.fetchall()}

        # 2. Prepare Data
        insert_values = []
        for _, row in df.iterrows():
            dept_id = dept_map.get(row["department_name"])

            # --- DEBUGGING SPRINT ---
            # We explicitly check the tuple we are about to create
            s_id = row["student_id"]
            year = row["enrollment_year"]
            grade = row["grade"]

            # Print ONLY if values look dangerous
            # Postgres Integer Max: ~2 Billion
            # Postgres BigInt Max: ~9 Quintillion (9,223,372,036,854,775,807)

            huge_limit = 2000000000  # 2 Billion

            if (
                (isinstance(s_id, int) and s_id > huge_limit)
                or (isinstance(year, int) and year > huge_limit)
                or (
                    isinstance(grade, (int, float))
                    and grade is not None
                    and grade > huge_limit
                )
            ):
                print(f"⚠️ SUSPICIOUS DATA DETECTED: {row.to_dict()}")

            insert_values.append(
                (s_id, row["full_name"], row["email"], year, grade, dept_id)
            )

        # 3. Print the payload (The smoking gun)
        # print(f"👀 PREVIEW: Sending {len(insert_values)} rows to DB.")
        # print(f"👀 DATA: {insert_values}")

        # 4. Upsert
        query = """
            INSERT INTO students (student_id, full_name, email, enrollment_year, grade, department_id)
            VALUES %s
            ON CONFLICT (student_id) DO UPDATE SET
                full_name = EXCLUDED.full_name,
                email = EXCLUDED.email,
                enrollment_year = EXCLUDED.enrollment_year,
                grade = EXCLUDED.grade,
                department_id = EXCLUDED.department_id;
        """

        psycopg2.extras.execute_values(cur, query, insert_values)
        conn.commit()
        print(f"✅ Success! {len(insert_values)} rows synced.")

    except Exception as e:
        print(f"❌ Load Failed: {e}")
        conn.rollback()
    finally:
        cur.close()
        conn.close()
