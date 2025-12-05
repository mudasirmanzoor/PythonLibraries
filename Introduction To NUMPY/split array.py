# Spilitting of an Array

import numpy as np
a = np.array([20,40,30,40,10,20])
print(np.array_split(a,3)) # 3 Here means i have to split it in an 3 Number of Arrays


# Now if we were having 2D Array and we have to Divide it an array of 3

import numpy as np
b = np.array([20,40,30],[40,10,20])
print(np.array_split(b,5))
