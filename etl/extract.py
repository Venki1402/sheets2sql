import gspread
import pandas as pd


def extract_from_sheets(sheet_name, creds_file):
    """Fetches raw data from Google Sheets."""
    print("📥 EXTRACT: Fetching data...")
    try:
        gc = gspread.service_account(filename=creds_file)
        sh = gc.open(sheet_name)
        worksheet = sh.sheet1

        # Get all values as a list of lists
        raw_data = worksheet.get_all_values()
        if not raw_data:
            raise ValueError("Sheet is empty")

        headers = raw_data[0]
        rows = raw_data[1:]

        # Handle rows that are longer than the headers (The "Charlie" case)
        max_cols = max(len(r) for r in rows)
        if max_cols > len(headers):
            for i in range(len(headers), max_cols):
                # We name the overflow columns 'extra_6', 'extra_7', etc.
                headers.append(f"extra_{i}")

        df = pd.DataFrame(rows, columns=headers)
        print(f"   -> Fetched {len(df)} rows.")
        return df

    except Exception as e:
        print(f"❌ Extraction Failed: {e}")
        return None
