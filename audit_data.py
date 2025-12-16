import gspread
import pandas as pd


def audit_data():
    # 1. Connect to Google Sheets
    gc = gspread.service_account(filename="service_account.json")
    sh = gc.open("Migration Data")
    worksheet = sh.sheet1

    # 2. Get all records as a list of dictionaries
    data = worksheet.get_all_records()

    # 3. Load into Pandas DataFrame
    df = pd.DataFrame(data)

    print("--- 📊 DATA AUDIT REPORT ---")

    # Check 1: Basic Info & Missing Values
    print("\n1. Missing Values per Column:")
    print(df.isnull().sum())
    # Note: gspread might load empty strings '' instead of NaN. Let's check for empty strings.
    print((df == "").sum())

    # Check 2: Duplicate Rows
    duplicates = df[df.duplicated()]
    print(f"\n2. Duplicate Rows Found: {len(duplicates)}")
    if not duplicates.empty:
        print(duplicates)

    # Check 3: Categorical Inconsistencies (e.g., 'CS' vs 'Computer Science')
    print("\n3. Unique Majors (Check for inconsistencies):")
    print(df["major"].unique())

    # Check 4: Data Type Validity (Year should be numeric)
    # We try to convert year to numeric; errors='coerce' turns text like '202e' into NaN
    non_numeric_years = pd.to_numeric(df["enrollment_year"], errors="coerce").isna()
    print(f"\n4. Rows with invalid Enrollment Year: {non_numeric_years.sum()}")
    if non_numeric_years.sum() > 0:
        print(df[non_numeric_years])


if __name__ == "__main__":
    audit_data()
