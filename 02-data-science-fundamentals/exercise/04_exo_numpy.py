# Mini Project: Student Grades Analysis
#
# Objective:
# Analyze students' grades using NumPy Boolean Indexing and Filtering.
#
# Each student has three grades:
# - Mathematics
# - Python
# - Statistics
#
# Tasks:
# 1. Calculate the average grade of each student.
# 2. Identify students who passed (average >= 10).
# 3. Display students who passed.
# 4. Display students who failed.
# 5. Identify students with a Python grade >= 15.
# 6. Identify students who passed and scored at least 15 in Python.

import numpy as np

students = np.array([
    "Nante",
    "Jonthane",
    "Solo",
    "Michelle",
    "Anna",
    "Eric"
])

# Notes : Mathématiques, Python, Statistiques
grades = np.array([
    [12, 15, 14],
    [8, 9, 11],
    [16, 18, 17],
    [10, 12, 8],
    [7, 6, 9],
    [15, 14, 16]
])

#  here we use colomns for Calculate the average grade for each student
averages = np.mean(grades, axis=1)

passed = averages >= 10

print("Display students who passed: ")
print(students[passed])

print("\nStudents who failed:")
print(students[~passed])


student_in_grade = grades[:, 1] >= 15
print("\nStudents with a  grade >= 15:")
print(students[student_in_grade])


passed_and_good_in_python = (averages >= 10) & (grades[:, 1] >= 15)
print("\nStudents who passed and scored >= 15 in Python:")
print(students[passed_and_good_in_python])