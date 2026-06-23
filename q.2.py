import numpy as np

matrix = np.array([
    [10, 15, 20, 25],
    [30, 35, 40, 45],
    [50, 55, 60, 65],
    [70, 75, 80, 85]
])

print("Original Matrix:")
print(matrix)

print("\nDiagonal Elements:")
print(np.diag(matrix))

# Replacing even numbers with 0
matrix[matrix % 2 == 0] = 0

print("\nMatrix After Replacing Even Numbers:")
print(matrix)

print("\nIndex of Maximum Element:")
print(np.argmax(matrix))