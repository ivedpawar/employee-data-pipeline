from faker import Faker
import pandas as pd
import random

fake = Faker()

departments = ["HR", "IT", "Finance", "Sales", "Analytics"]
job_titles = [
    "Software Engineer",
    "Data Analyst",
    "Manager",
    "HR Executive",
    "Sales Associate"
]

data = []

for i in range(1000):
    first_name = fake.first_name()
    last_name = fake.last_name()

    # Introduce mixed casing
    if random.random() < 0.3:
        first_name = first_name.upper()
    if random.random() < 0.3:
        last_name = last_name.lower()

    # Email (some invalid)
    email = f"{first_name}.{last_name}@company.com"
    if random.random() < 0.2:
        email = email.upper()
    if random.random() < 0.1:
        email = random.choice([
            f"{first_name}@company",
            "invalid_email",
            "",
            None
        ])

    # Salary with formatting issues
    salary = random.randint(30000, 120000)
    if random.random() < 0.5:
        salary = f"${salary:,}"

    # Future hire dates (intentional error)
    hire_date = fake.date_between(start_date="-10y", end_date="+2y")

    row = {
        "employee_id": random.randint(1000, 2000),
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "hire_date": hire_date,
        "job_title": random.choice(job_titles),
        "department": random.choice(departments),
        "salary": salary,
        "manager_id": random.randint(2000, 3000) if random.random() > 0.2 else None,
        "address": fake.address().replace("\n", ", "),
        "city": fake.city(),
        "state": fake.state_abbr(),
        "zip_code": fake.zipcode(),
        "birth_date": fake.date_of_birth(minimum_age=22, maximum_age=60),
        "status": random.choice(["Active", "Inactive", "active", "INACTIVE"])
    }

    data.append(row)

# Add duplicates intentionally
data.extend(data[:20])

df = pd.DataFrame(data)

df.to_csv("employees_raw.csv", index=False)

print("✅ employees_raw.csv generated successfully with correct structure!")