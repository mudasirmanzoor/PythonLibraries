# in this we will understnad the numpy sort function

import numpy as np 
arr = np.array([2,1,6,3,4,9,0])
print(np.sort(arr))

ar = np.array([3,4,1,7,8])
s = np.where(ar % 2 == 0) # it means we want those elements which are divided 2 and reminder we get is 0
print (s)