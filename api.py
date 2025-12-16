from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, Union
import pandas as pd

# --- IMPORT YOUR EXISTING PIPELINE ---
from etl.transform import clean_data
from etl.load import load_to_postgres
from dotenv import load_dotenv

app = FastAPI()
load_dotenv()


# 1. Define the Data Model (Matches your Sheet columns)
class Student(BaseModel):
    student_id: int
    full_name: str
    email: Optional[str] = None
    major: str
    enrollment_year: Optional[Union[str, int, float]] = None
    grade: Optional[Union[str, int, float]] = None


@app.post("/sync-student")
def sync_student(student: Student):
    print(f"📥 API RECEIVED: {student.full_name}")

    try:
        raw_data = [
            {
                "student_id": student.student_id,
                "full_name": student.full_name,
                "email": student.email,
                "major": student.major,
                "enrollment_year": str(student.enrollment_year)
                if student.enrollment_year is not None
                else None,
                "grade": str(student.grade) if student.grade is not None else None,
                "extra_6": "",  # Placeholder for the "Charlie" shift logic
            }
        ]

        raw_df = pd.DataFrame(raw_data)

        # 3. REUSE TRANSFORM LOGIC
        # This will fix types, handle 'NaNs', and map Departments
        clean_df = clean_data(raw_df)

        if clean_df.empty:
            return {
                "status": "skipped",
                "message": "Data was filtered out by cleaning rules (e.g. invalid grade)",
            }

        # 4. REUSE LOAD LOGIC
        # This inserts into NeonDB
        load_to_postgres(clean_df)

        return {"status": "success", "message": "Synced via ETL Pipeline"}

    except Exception as e:
        print(f"❌ API ERROR: {e}")
        raise HTTPException(status_code=500, detail=str(e))
