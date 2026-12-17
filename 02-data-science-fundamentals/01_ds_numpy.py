import numpy as np

nombres = np.array([1,2,3,4])

resultat = nombres * 2

print(resultat) # [ 2  4  6  8 10]

# table filled with 0
matrix_zeroes = np.zeros((3,3))
# print(matrix_zeroes)

# table filled with 0
matrix_ones = np.ones((2,4))

# generate a sequence with step
range_array = np.arange(1, 10, 2)

# generate regularly spaced values
linspace_array = np.linspace(0, 10, 5)
# print(linspace_array)

# Manipulating Array
notes = np.array([12, 15, 18, 10, 14, 16])

# print(notes[0])   # 12 
# print(notes[2])   # 18 
# print(notes[-1])  # 16 

reshaped = notes.reshape((2,3))
print(reshaped)

# Add dimension
arr_dim = np.array([5,6,7,8])
expanded = arr_dim[:, np.newaxis]
print(expanded)

#For a 2D array, we use [row, column].
array_2d = np.array([
    [12, 15, 18],
    [10, 14, 16],
    [17, 19, 13]
])

# print(array_2d[0, 0])  # 12
# print(array_2d[1, 2])  # 16
# print(array_2d[2, 1])  # 19

# Basic operations on Arrays
# Element-wise Operations
# Mathemtical Operations ( +, -, *, /)

add_tow_arr = nombres + arr_dim
#print(add_tow_arr)

print(np.sqrt(nombres))
print(np.sum(nombres))
print(np.mean(nombres))

# Array Indexing, Slicing, and Reshaping

# Slicing
# - start: starting index.
# - stop: ending index (exclusive).
# - step: interval between elements.

values = np.array([10, 20, 30, 40, 50, 60])

print("\n",values[1:4])
# [20 30 40]

print("\n",values[:3])
# [10 20 30]

print("\n",values[2:])
# [30 40 50 60]

print("\n",values[::2])
# [10 30 50]

print("\n",values[::-1])
# [60 50 40 30 20 10]

#Slicing on a 2D array

data = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

# Première ligne
print("\n",data[0, :])

# Première colonne
print("\n",data[:, 0])

# Deux premières lignes
print("\n",data[:2, :])

# Deux premières lignes et deux premières colonnes
print("\n",data[:2, :2])

