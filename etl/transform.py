import pandas as pd

# Map shorthand to official department names
MAJOR_MAPPING = {
    "CS": "Computer Science",
    "computer science": "Computer Science",
    "Math": "Math",
    "Physics": "Physics",
    "Chemistry": "Chemistry",
}


def clean_data(df):
    print("⚙️ TRANSFORM: Cleaning and Validating data...")
    clean_rows = []

    for index, row in df.iterrows():
        # Convert row to a safe dictionary
        data = row.to_dict()

        # --- 1. Fix Column Shifts (The "Charlie" Case) ---
        # If 'extra_6' (column G) has data, the row is shifted right.
        extra = data.get("extra_6", "")
        if extra and str(extra).strip():
            # Shift values back to their correct slots
            data["major"] = data["enrollment_year"]  # "Math" moves to Major
            data["enrollment_year"] = data["grade"]  # "2024" moves to Year
            data["grade"] = extra  # "88" moves to Grade

            # Email is usually empty in these shifted rows
            if not data["email"]:
                data["email"] = None

        # --- 2. Normalize Text ---
        major_raw = str(data.get("major", "")).strip()
        # Map "CS" -> "Computer Science" or Title Case others
        dept_name = MAJOR_MAPPING.get(major_raw, major_raw.title())

        # --- 3. Validate & Clean Numbers ---

        # Clean Year (Constraint: 1900 < year < 2100)
        try:
            # Handle "202e" -> 2020
            y_str = str(data["enrollment_year"]).replace("e", "0")
            year = int(float(y_str))

            # DB Check Constraint Logic:
            if year < 1900 or year > 2100:
                year = None  # Invalid year
        except:
            year = None

        # Clean Grade (Constraint: 0 <= grade <= 100)
        try:
            # If grade is "A", this fails -> None
            g_val = int(float(data.get("grade", 0)))

            # DB Check Constraint Logic:
            if g_val < 0 or g_val > 100:
                print(
                    f"   ⚠️ Dropping invalid grade: {g_val} for Student {data.get('student_id')}"
                )
                g_val = None
        except:
            g_val = None

        # Clean Student ID (Must be BigInt safe)
        try:
            s_id = int(data.get("student_id", 0))
            # Safety check: If ID is > 9 Quintillion, ignore row or flag it
            if s_id > 9223372036854775807:
                print(f"   🚨 SKIPPING MONSTER ID: {s_id}")
                continue
        except:
            continue  # Skip rows with no ID

        # --- 4. Build Clean Row ---
        clean_rows.append(
            {
                "student_id": s_id,
                "full_name": data.get("full_name"),
                "email": data.get("email") or None,
                "department_name": dept_name,
                "enrollment_year": year,
                "grade": g_val,
            }
        )

    # Deduplicate by ID
    clean_df = pd.DataFrame(clean_rows)

    # Remove rows with no ID
    clean_df = clean_df.dropna(subset=["student_id"])

    # Deduplicate
    clean_df = clean_df.drop_duplicates(subset=["student_id"], keep="last")

    # Convert everything to "Object" type (allows mixing Integers and None)
    # Replace 'nan' with Python 'None'
    clean_df = clean_df.astype(object).where(pd.notnull(clean_df), None)

    print(f"   -> Data Cleaned. {len(clean_df)} valid rows ready.")
    return clean_df
