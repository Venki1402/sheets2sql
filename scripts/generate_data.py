import pandas as pd
import numpy as np
import json
import random
from datetime import datetime, timedelta

# --- CONFIG ---
NUM_ROWS = 100000  # Large enough to notice DB slowness
START_DATE = datetime(2023, 1, 1)


def generate_sales_csv():
    print(f"Generating {NUM_ROWS} sales records...")

    dates = [
        START_DATE + timedelta(days=random.randint(0, 365)) for _ in range(NUM_ROWS)
    ]
    products = ["Laptop", "Mouse", "Monitor", "Keyboard", "Headphones", "Phone"]
    regions = ["North", "South", "East", "West"]

    data = {
        "transaction_id": range(1, NUM_ROWS + 1),
        "date": dates,
        "product": np.random.choice(products, NUM_ROWS),
        "region": np.random.choice(regions, NUM_ROWS),
        "amount": np.round(np.random.uniform(20.0, 2000.0, NUM_ROWS), 2),
        "quantity": np.random.randint(1, 10, NUM_ROWS),
    }

    df = pd.DataFrame(data)
    df.to_csv("sales_data.csv", index=False)
    print("✅ Created sales_data.csv")


def generate_messy_logs_json():
    print(f"Generating {NUM_ROWS} messy log records...")

    logs = []
    levels = ["INFO", "ERROR", "WARNING"]

    for i in range(NUM_ROWS):
        log_entry = {
            "log_id": f"log_{i}",
            "timestamp": (START_DATE + timedelta(minutes=i)).isoformat(),
            "level": random.choice(levels),
            # Messy part: 'details' is a nested JSON object
            "details": {
                "user_id": random.randint(1000, 9999),
                "ip": f"192.168.1.{random.randint(1, 255)}",
                # Sometimes this field is missing
                "error_code": random.choice([404, 500, None])
                if random.random() > 0.7
                else None,
            },
        }
        logs.append(log_entry)

    with open("app_logs.json", "w") as f:
        json.dump(logs, f)
    print("✅ Created app_logs.json")


if __name__ == "__main__":
    generate_sales_csv()
    generate_messy_logs_json()
