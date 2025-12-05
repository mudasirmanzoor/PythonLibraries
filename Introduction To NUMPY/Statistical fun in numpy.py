# Statistical functions in NumPy are functions that help you analyze numbers by finding averages, minimum, maximum, variations, etc
# Think of them like tools to summarize and understand data

import numpy as np
arr = np.array([10, 20, 30, 40]) # mean() = Avrage value
print(np.mean(arr))


import numpy as np
arr = np.array([5, 10, 20]) # Median() = Middle value
print(np.median(arr))

arr = np.array([3, 8, 1, 9]) # Min() = smallest value
print(np.min(arr))

arr = np.array([3, 8, 1, 9]) # largest value
print(np.max(arr))
 
arr = np.array([4, 6, 10]) # Sum() = Adds all values
print(np.sum(arr))


# Statistical Functions in NumPy

# 1. mean() = Average value
# 2. median()	Middle value
# 3. min()	Smallest number
# 4. max()	Largest number
# 5. sum()	Total
# 6. std()	Standard deviation
# 7. var()	Variance
# 8. percentile()	Value at given percentile
# 9. argmin()	Index of min value
# 10. argmax()	Index of max value

# important : In NumPy, there is no direct mode() function, but you can easily find the mode by writing your own logic

import numpy as np

arr = np.array([1, 2, 2, 3, 3, 3, 4])

values, counts = np.unique(arr, return_counts=True) # returns unique values and how many times each appears
mode = values[counts.argmax()]

print("Mode:", mode)


