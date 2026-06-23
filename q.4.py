import numpy as np

array1 = np.linspace(1, 10, 5)

array2 = np.zeros(5)

array3 = np.ones(5)

final_array = np.vstack((array1, array2, array3))

print("Combined Array:")
print(final_array)