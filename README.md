# Employee Data Pipeline (Spark + PostgreSQL + Docker)

#Overview
This project implements an end-to-end data pipeline using Apache Spark and PostgreSQL. It generates raw employee data with quality issues, cleans and transforms it using PySpark, and loads it into a PostgreSQL database.

---

#Tech Stack
- Python (Faker, Pandas)
- Apache Spark (PySpark)
- PostgreSQL
- Docker & Docker Compose

---

#Setup Instructions

# 1. Start Docker Containers
docker compose up -d

# 2. Generate Raw Data
python scripts/generate_data.py

# 3. Run Spark Job
docker exec -it spark /opt/spark/bin/spark-submit --jars /app/postgresql-42.6.2.jar /app/spark_job/employee_pipeline.py

# 4. Verify Data
docker exec -it postgres_db psql -U user -d employee_db

Run:
SELECT COUNT(*) FROM employees_clean;

---

# Pipeline Flow
1. Generate raw CSV data with Faker
2. Perform data cleaning using Spark:
   - Remove duplicates
   - Validate email formats
   - Remove future hire dates
3. Transform data:
   - Standardize names
   - Clean salary
   - Create salary bands
   - Calculate age and tenure
4. Load cleaned data into PostgreSQL

---

# Project Structure
employee-pipeline/
│
├── docker-compose.yml
├── employees_raw.csv
├── postgresql-42.6.2.jar
│
├── scripts/
│   └── generate_data.py
│
├── spark_job/
│   └── employee_pipeline.py 
│
├── sql/
│   └── create_tables.sql

---

# Features
- Handles bad data (invalid emails, duplicates, nulls)
- Uses Spark transformations
- JDBC integration with PostgreSQL
- Fully containerized setup

---

#Outcome
Processed ~1000 raw records into ~480 clean records after validation and filtering.
