from dotenv import load_dotenv
from etl.extract import extract_from_sheets
from etl.transform import clean_data
from etl.load import load_to_postgres

# Configuration
SHEET_NAME = "Migration Data"
CREDS_FILE = "service_account.json"


def run_pipeline():
    load_dotenv()

    # 1. Extract
    raw_df = extract_from_sheets(SHEET_NAME, CREDS_FILE)
    if raw_df is None:
        return

    # 2. Transform (Will filter out the monster numbers)
    clean_df = clean_data(raw_df)

    # 3. Load
    if not clean_df.empty:
        load_to_postgres(clean_df)
    else:
        print("⚠️ No valid data to load.")


if __name__ == "__main__":
    run_pipeline()
