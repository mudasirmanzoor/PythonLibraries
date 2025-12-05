# now how t o inspect an array that we created

import numpy as np

a = [30,40,20,40,30]
arr = np.array(a)
print(arr)

print(arr.shape) # rows,columns i take only here columns thats why 5 is number of columns
print(len(arr))  # Number of elements 
print(type(arr)) # Data type of varible
print(arr.dtype) # Datatype of array

print(arr.astype(int)) # conversion of data type