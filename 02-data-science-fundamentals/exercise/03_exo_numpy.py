import numpy as np

# Exercise 2 : Generate and Filter a Random Dataset

numbers_random = np.random.randint(1, 51, size=(5,5))
print("Original numbers : \n", numbers_random)

# Filter values >25 and replace with 0
numbers_random[numbers_random > 25] = 0
print("Modified numbers data : \n", numbers_random)

#calculate sumary stats
print("Sum :\n", np.sum(numbers_random))
print("Mean :\n", np.mean(numbers_random))
print("Ecart Type :\n", np.std(numbers_random))
