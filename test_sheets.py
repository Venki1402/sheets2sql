import gspread


def test_sheets():
    try:
        # 1. Connect using the credentials file
        # This looks for service_account.json in the same folder
        gc = gspread.service_account(filename="service_account.json")

        # 2. Open the spreadsheet by name
        sh = gc.open("Migration Data")

        # 3. Select the first worksheet (Tab)
        worksheet = sh.sheet1

        # 4. Read the value in cell A1
        val = worksheet.acell("A1").value

        print("✅ Success! Connected to Google Sheets.")
        print(f"Value in A1: {val}")

    except Exception as e:
        print(f"❌ Error: {e}")
        print(
            "Tip: Did you share the sheet with the client_email inside your JSON file?"
        )


if __name__ == "__main__":
    test_sheets()
