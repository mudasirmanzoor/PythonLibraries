# Adding and Removing elements in the Array

# np.append (h,g) = Append items to an array
# np.insert (a,1,5) = insert items in array
# np.delete (a,[1]) = Delete items from an array

import numpy as np 
a = np.array([20,40,60,80])
# print(np.append(a,[90,100])) # This is how we add the elements

#Now if we want to insert at a specific index we will do

# print(np.insert(a,1,50)) # it means at index 1 the value 50 will be inserted

# Now if we have to remove or delete any element we will do

print(np.delete(a,1))

