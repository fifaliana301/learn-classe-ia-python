import numpy as np
#  is a mechanism that allows you to perform element-by-element arithmetic 
# operations on arrays of different sizes or shapes

# Array and scalar broadcasting

prix = np.array([100, 200, 300, 400, 500])

prix_ttc = prix * 1.20

print(prix_ttc)

# Broadcasting between a 2D array and a 1D array
notes = np.array([
    [12, 15, 18],
    [1, 14, 6],
    [17, 19, 13]
])
bonus = np.array([2, 3, 1])

resultat = notes + bonus

print(resultat)

# Aggregations Functions
# Aggresgation functions compute summary statistics for arrays
# Common Functions

print("Sum : \n", np.sum(notes))
print("Mean : \n", np.mean(notes))
print("Max : \n", np.max(notes))
print("Min : \n", np.min(notes))
print("Ecart Type: \n", np.std(notes))
print("Sum along rows: \n", np.sum(notes ,axis=1))
print("Sum along columns: \n", np.sum(notes ,axis=0))

# Boolean Indexing and Filtering
# Use boolean values (True or False) to filter elements in a NumPy array.

# Example

# Retrieve all grades greater than or equal to 15

grades = notes[notes >= 15]
print("Gardes: \n", grades)

# Select the rows where the first note is >= 10
students_admis = notes[notes[:, 0] >= 10]
print('students_admis: \n', students_admis)

# Add 2 points to scores below 10
scores = np.array([12, 8, 15, 9, 18, 6, 14])
scores[scores < 10] += 2
print("Scores below 10 : \n", scores)

# Retrieve the positions of notes with a value of 15 or greater
indices = np.where(scores >= 15)
print("Indices : \n", indices )

# Replace Values Based on a Condition
scores_1 = np.array([12, 8, 15, 9, 18, 6, 14])
resultat_1 = np.where(scores_1 >= 10, "Admis", "Échec")
print("Replace Values Based : \n",resultat_1)