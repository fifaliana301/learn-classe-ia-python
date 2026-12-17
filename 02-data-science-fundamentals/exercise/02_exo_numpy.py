import numpy as np

# Exercise 1 : Broadcasting Operations

matrix = np.array([
    [1,2,3], 
    [3,2,1],
    [4,5,6]
])
vector = np.array([1,0,-1])

resultat_add = matrix + vector
print("Add: \n", resultat_add)

resultat_mul = matrix * vector
print("Multiplication: \n", resultat_mul)


