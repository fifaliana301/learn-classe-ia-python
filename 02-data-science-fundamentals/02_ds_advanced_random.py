import numpy as np

# Random Number generation and setting seeds

# Generate one random decimal number
random_number_decimal = np.random.rand(3,3)
print("random decimal number : \n ",random_number_decimal)

# Generate 5 random numbers from a standard normal distribution
numbers_1 = np.random.randn(3,3)
print(numbers_1)

# Generate 5 random integers between 1 and 100
random_integers = np.random.randint(1, 101, size=5)

print("random integers : \n",random_integers)

students = np.array(["Alice", "Bob", "John", "Sarah", "David"])

# Select 3 random students without replacement
selected_students = np.random.choice(students, size=4, replace=False)

print("Select 3 random : \n",selected_students)

# Set the random seed ,the values are same
np.random.seed(42)

# Generate 5 random integers
numbers = np.random.randint(1, 101, size=5)

print("random seed : \n",numbers)