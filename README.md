# 📊 sheets2sql

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-NeonDB-0064a5) ![Google Sheets](https://img.shields.io/badge/Source-Google%20Sheets-34A853) ![FastAPI](https://img.shields.io/badge/API-FastAPI-009688) ![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-FF4B4B)

**sheets2sql** is a robust, full-stack Data Engineering pipeline that migrates, cleans, and synchronizes legacy data from **Google Sheets** to a **NeonDB (PostgreSQL)** data warehouse. This project demonstrates handling messy real-world data, implementing real-time webhooks, and optimizing high-volume SQL queries.

## 📺 Automation Demo
*Watch the real-time synchronization from Google Sheets to NeonDB via the Google Apps Script & FastAPI webhook bridge:*



https://github.com/user-attachments/assets/9fccd1b5-2f2b-49eb-9202-5aceae7acdaa



## 🏗️ Architecture

The pipeline supports both **Batch** (Daily Schedule) and **Real-Time** (Event-Driven) ingestion.

```mermaid
graph LR
    A[Google Sheets] -- 1. Extract (Batch) --> B(Python ETL)
    A -- 2. Webhook (Real-Time) --> C(Apps Script)
    C -- JSON POST --> D[FastAPI Server]
    D -- Reuse Logic --> B
    B -- Transform & Validate --> E{Pandas Cleaning}
    E -- Load (Upsert) --> F[(NeonDB Postgres)]
    F --> G[Streamlit Dashboard]
    F --> H[Materialized Views]
```

## ✨ Key Features

* **🛡️ Data Quality Firewall:**
    * Automatically detects and fixes **Column Shifts** (e.g., when a missing CSV field shifts data left).
    * Sanitizes mixed types (e.g., converting `202e` typos to `2020` or handling `NaNs` in Integer columns).
* **⚡ Hybrid Automation:**
    * **Batch:** Cron job runs daily for full reconciliation.
    * **Real-Time:** Google Apps Script triggers immediate updates via a Python/FastAPI webhook.
* **📈 High-Performance SQL:**
    * Optimized for 100k+ rows using **JSONB** storage and **GIN Indexes**.
    * Reduces query time from **55ms** to **2ms** using Materialized Views.
* **📊 Analytics Dashboard:** Interactive Streamlit app to visualize student performance metrics.

## 🛠️ Tech Stack

* **Language:** Python 3.9+
* **Database:** PostgreSQL (Neon Serverless)
* **ETL Framework:** Pandas, Psycopg2
* **API & Webhooks:** FastAPI, Uvicorn, Ngrok, Google Apps Script
* **Visualization:** Streamlit
* **Infrastructure:** Local Cron, Dotenv

## 📂 Project Structure

```bash
sheets2sql/
├── api.py               # FastAPI server for real-time webhooks
├── main.py              # Entry point for standard Batch ETL
├── etl_batch.py         # Entry point for High-Volume Batch ETL (100k rows)
├── app_logs.json        # Generated test data (Messy JSON)
├── requirements.txt     # Python dependencies
├── .env                 # Database credentials & config (Excluded from Git)
├── .env.example         # Template for environment variables
├── service_account.json # Google Cloud credentials (Excluded from Git)
│
├── etl/                 # Core ETL Logic Package
│   ├── extract.py       # Google Sheets API connection
│   ├── transform.py     # Pandas cleaning & validation rules
│   └── load.py          # PostgreSQL Batch Upsert logic
│
├── frontend/            # Visualization
│   └── dashboard.py     # Streamlit Analytics App
│
├── scripts/             # Utility & Setup Scripts
│   ├── generate_data.py # Synthetic data generator (100k rows)
│   ├── init_db.py       # Database table initialization
│   ├── audit_data.py    # Pre-migration data checks
│   ├── test_sheets.py   # Connection verification
│   └── test_db_connection.py
│
└── sql/                 # Database Schemas
    ├── schema.sql       # Table definitions (students, sales, app_logs)
    └── seed.sql         # Initial data seeding
```

## 🚀 Setup & Installation

### 1. Clone the Repository
```bash
git clone [https://github.com/Venki1402/sheets2sql.git](https://github.com/Venki1402/sheets2sql.git)
cd sheets2sql
```

### 2. Environment Setup
Create a virtual environment and install dependencies:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Configuration
Create a .env file in the root directory (use .env.example as a guide):
```bash
DATABASE_URL=postgresql://user:pass@ep-hostname.aws.neon.tech/neondb?sslmode=require
```

Note: You also need a service_account.json file from Google Cloud Console for Sheets API access.

## How to Run

### A. Manual Batch Run
Trigger the full ETL process manually:
```bash
python main.py
```

### B. Real-Time Sync (Webhook)
1. Start the local API server:
```bash
uvicorn api:app --reload --port 8000
```
2. Expose to internet (for Google Sheets):
```bash
ngrok http 8000
```
3. Update the Google Apps Script with your Ngrok URL.


### C. Analytics Dashboard
Launch the visualization tool:
```bash
streamlit run frontend/dashboard.py
```

## 📊 Performance Benchmarks

Tested on 100,000 synthetic records.

| Operation | Strategy | Execution Time |
| :--- | :--- | :--- |
| **Log Search** (Find Error 500) | Sequential Scan | ~55 ms |
| | **GIN Index (JSONB)** | **~2 ms** 🚀 |
| **Revenue Aggregation** | Group By Query | ~45 ms |
| | **Materialized View** | **~1 ms** ⚡ |

## 🛡️ Data Handling Logic

The pipeline handles common "dirty data" scenarios found in spreadsheets:

1.  **The "Charlie" Shift:** Detects rows where data has shifted columns due to missing delimiters and realigns them programmatically.
2.  **Type Safety:** Enforces strict types (`BigInt` for IDs) while gracefully handling Excel-style oddities (`"A"` in a grade column is converted to `NULL`).
3.  **Idempotency:** Uses `ON CONFLICT DO UPDATE` to ensure re-running the script does not create duplicate rows.

## 🤝 Contributing

1.  Fork the repo
2.  Create your feature branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

---



