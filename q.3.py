import numpy as np

first_matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

second_matrix = np.array([
    [9, 8, 7],
    [6, 5, 4],
    [3, 2, 1]
])

print("Addition:")
print(first_matrix + second_matrix)

print("\nSubtraction:")
print(first_matrix - second_matrix)

print("\nMatrix Multiplication:")
print(np.matmul(first_matrix, second_matrix))