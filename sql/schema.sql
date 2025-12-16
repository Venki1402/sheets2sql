-- sql/schema.sql

-- 1. Drop tables if they exist (Order matters due to foreign keys)
DROP TABLE IF EXISTS students;
DROP TABLE IF EXISTS departments;

-- 2. Create Departments table (Lookup table)
CREATE TABLE departments (
    department_id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL
);

-- 3. Create Students table
CREATE TABLE students (
    student_id INTEGER PRIMARY KEY, -- We will use the ID provided in the sheet
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(255),
    enrollment_year INTEGER CHECK (enrollment_year > 1900 AND enrollment_year < 2100),
    grade INTEGER CHECK (grade >= 0 AND grade <= 100),
    department_id INTEGER REFERENCES departments(department_id) ON DELETE SET NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);