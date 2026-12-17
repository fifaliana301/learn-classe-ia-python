# Exo 1 : generate Array for Basic Mathematical Operations

import numpy as np

table1 = np.arange(1,6)
table2 = np.arange(6,11)

print("Add:", table1 + table2)
print("Sub:", table2 - table1)
print("Mutiply:", table1 * table2)
print("Divide:", table1 / table2)

# Ex 2 : Creta a 3x3 Matrix and Perform Operations

matrix_three = np.array([[1,2,3], [4,5,6], [7,8,9]])
print("Original Matrix: \n", matrix_three)

# Transpose
transpose = matrix_three.T
print("Transpose:\n", transpose)

another_matrix = np.array([[9,8,7], [6,5,4], [3,2,1]])

print("Addition \n:", matrix_three + matrix_three)
print("Mutiply:", another_matrix * another_matrix)