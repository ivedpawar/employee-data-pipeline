from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *

spark = SparkSession.builder \
    .appName("Employee Pipeline") \
    .getOrCreate()

# Read CSV
df = spark.read.csv("/app/employees_raw.csv", header=True, inferSchema=True)

# ==============================
# 1. DATA CLEANING
# ==============================

# Remove duplicates
df = df.dropDuplicates(["employee_id"])

# Remove null employee_id
df = df.filter(col("employee_id").isNotNull())

# Email validation
df = df.filter(col("email").rlike("^[A-Za-z0-9+_.-]+@[A-Za-z0-9.-]+$"))

# Remove future hire_date
df = df.filter(col("hire_date") <= current_date())

# ==============================
# 2. TRANSFORMATIONS
# ==============================

# Proper case names
df = df.withColumn("first_name", initcap(col("first_name"))) \
       .withColumn("last_name", initcap(col("last_name")))

# Full name
df = df.withColumn("full_name", concat_ws(" ", col("first_name"), col("last_name")))

# Lowercase email
df = df.withColumn("email", lower(col("email")))

# Extract email domain
df = df.withColumn("email_domain", split(col("email"), "@").getItem(1))

# Clean salary (remove $ and commas)
df = df.withColumn("salary",
    regexp_replace(col("salary"), "[$,]", "").cast("double")
)

# Salary band
df = df.withColumn("salary_band",
    when(col("salary") < 50000, "Junior")
    .when((col("salary") >= 50000) & (col("salary") <= 80000), "Mid")
    .otherwise("Senior")
)

# Age calculation
df = df.withColumn("age",
    floor(datediff(current_date(), col("birth_date")) / 365)
)

# Tenure calculation
df = df.withColumn("tenure_years",
    round(datediff(current_date(), col("hire_date")) / 365, 1)
)

# ==============================
# 3. LOAD TO POSTGRES
# ==============================

df.write \
    .format("jdbc") \
    .option("url", "jdbc:postgresql://postgres_db:5432/employee_db") \
    .option("dbtable", "employees_clean") \
    .option("user", "user") \
    .option("password", "password") \
    .option("driver", "org.postgresql.Driver") \
    .mode("overwrite") \
    .save()

print("✅ Data successfully loaded to PostgreSQL")