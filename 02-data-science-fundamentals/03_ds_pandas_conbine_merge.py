import pandas as pd


students_1 = pd.DataFrame({
    "student_id": [1, 2],
    "name": ["Nante", "Solo"],
    "age": [22, 25]
})

students_2 = pd.DataFrame({
    "student_id": [1, 2],
    "name": ["Michelle", "Eric"],
    "age": [21, 24]
})

# Concatenate DataFrames vertically
result = pd.concat([students_1, students_2], axis=0)

# print(result)

student_names = pd.DataFrame({
    "name": ["Nante", "Solo", "Michelle"]
})

student_ages = pd.DataFrame({
    "age": [22, 25, 21]
})

# Concatenate DataFrames horizontally
result = pd.concat([student_names, student_ages], axis=1)

# Keep only common columns
result = pd.concat([students_1, students_2], ignore_index=True, join="inner")

# Merge DataFrames using student_id
result = pd.merge(
    students_1,
    students_2,
    on="student_id",
    how="inner"
)

# Join DataFrames using their indexes
students = pd.DataFrame({
    "name": ["Nante", "Solo", "Michelle"]
}, index=[1, 2, 3])

grades = pd.DataFrame({
    "python": [15, 18, 14],
    "math": [12, 16, 18]
}, index=[1, 2, 3])

result = students.join(grades)

# Join using left join
result = students.join(grades, how="left")