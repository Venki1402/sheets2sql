import streamlit as st
import pandas as pd
import psycopg2
import os
from dotenv import load_dotenv

# 1. Load Environment Variables
load_dotenv()

# 2. Page Configuration
st.set_page_config(page_title="Student Migration Dashboard", page_icon="🎓")

st.title("🎓 Student Performance Dashboard")
st.write("Live data from **NeonDB** (PostgreSQL)")


# 3. Connect to DB & Fetch Data
# We use @st.cache_data so it doesn't query the DB every time you click a button
@st.cache_data
def get_data():
    db_url = os.getenv("DATABASE_URL")
    conn = psycopg2.connect(db_url)

    # Query: Average Grade by Department
    query = """
        SELECT 
            d.name AS Department, 
            ROUND(AVG(s.grade), 2) as Average_Grade,
            COUNT(s.student_id) as Student_Count
        FROM students s
        JOIN departments d ON s.department_id = d.department_id
        WHERE s.grade IS NOT NULL
        GROUP BY d.name
        ORDER BY Average_Grade DESC;
    """

    df = pd.read_sql(query, conn)
    conn.close()
    return df


# 4. Load Data
try:
    df = get_data()

    # 5. Key Metrics (Top of Page)
    col1, col2, col3 = st.columns(3)
    col1.metric("Top Department", df.iloc[0]["department"])
    col2.metric("Highest Avg Grade", df.iloc[0]["average_grade"])
    col3.metric("Total Departments", len(df))

    st.divider()

    # 6. Visualization
    st.subheader("📊 Average Grade by Department")
    # Simple Bar Chart
    st.bar_chart(df, x="department", y="average_grade", color="#00E676")

    # 7. Raw Data Table
    st.subheader("📋 Detailed Data")
    st.dataframe(df)

except Exception as e:
    st.error(f"❌ Could not connect to database: {e}")

# Add a refresh button
if st.button("Refresh Data"):
    st.cache_data.clear()
    st.rerun()
