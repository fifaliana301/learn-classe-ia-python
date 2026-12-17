import pandas as pd

# Objectif : combiner les informations des étudiants, leurs notes et leurs informations personnelles dans un seul DataFrame.

# Students information
students = pd.DataFrame({
    "student_id": [1, 2, 3, 4],
    "name": ["Nante", "Solo", "Michelle", "Eric"],
    "age": [22, 25, 21, 24]
})

# Students grades
grades = pd.DataFrame({
    "student_id": [1, 2, 3, 4],
    "python": [15, 18, 14, 17],
    "math": [12, 16, 18, 15]
})

# Students cities
cities = pd.DataFrame({
    "student_id": [1, 2, 3, 4],
    "city": ["Paris", "Lyon", "Marseille", "Nice"]
})

# Merge students with grades
result = pd.merge(
    students,
    grades,
    on="student_id",
    how="inner"
)

# Merge the result with cities
result = pd.merge(
    result,
    cities,
    on="student_id",
    how="left"
)

# Calculate the average grade
result["average"] = (result["python"] + result["math"]) / 2

print(result)