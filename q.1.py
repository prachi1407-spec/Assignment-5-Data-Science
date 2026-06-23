import numpy as np

# Generating 20 random numbers between 1 and 100
numbers = np.random.randint(1, 101, 20)

print("Generated Array:")
print(numbers)

print("\nSmallest Number:", np.min(numbers))
print("Largest Number:", np.max(numbers))
print("Average Value:", np.mean(numbers))
print("Standard Deviation:", np.std(numbers))