import pandas as pd
import numpy as np

# Create a sample dataset
data = {
    "student_name": ["Nante", "Solo", "Michelle", "Eric", "Anna"],
    "student_age": ["22", "25", "21", "24", "23"],
    "python_grade": [15, 18, 14, 17, 12],
    "math_grade": [12, 16, 18, 15, 14]
}

df = pd.DataFrame(data)

# Rename a single column
df = df.rename(columns={"student_name": "name"})

# Rename multiple columns
df = df.rename(columns={
    "student_age": "age",
    "python_grade": "python",
    "math_grade": "math"
})

# Convert age column to integer
df["age"] = df["age"].astype(int) 

# Convert Python grades to float
df["python"] = df["python"].astype(float)

# Convert all column names to lowercase
df.columns = df.columns.str.lower()

# Remove unnecessary spaces from column names
df.columns = df.columns.str.strip()

# Create a new column
df["total_grade"] = df["python"] + df["math"]

# Calculate the average grade
df["average"] = (df["python"] + df["math"]) / 2

print(df[["name", "average"]])

# Méthode pd.to_datetime()
data1 = {
    "student": ["Nante", "Solo", "Eric"],
    "registration_date": ["2026-01-10", "2026-02-15", "2026-03-20"]
}

df_dates = pd.DataFrame(data1)

# Convert registration_date to datetime
df_dates["registration_date"] = pd.to_datetime(
    df_dates["registration_date"]
)

print(df_dates.dtypes)


# Combining and Merging DataFrames
