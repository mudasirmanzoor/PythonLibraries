# Combining and Splitting Arrays

import numpy as np

arr1 = np.array([[30,40], [50,10]])
arr2 = np.array([[5,5], [3,3]])

print(np.concatenate([arr1, arr2], axis=0)) # Vertical Concatination
print(np.concatenate([arr1, arr2], axis=1)) # Horizantal Concatination

# Axis = 0 it means Add Rows (vertical stack)
# Axis = 1 it means Add columns (horizantal stack)

print(np.vstack([arr1,arr2]))  # it also gives us vertical cocatination