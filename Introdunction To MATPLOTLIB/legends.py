# Working with legends matplotlib

import matplotlib.pyplot as plt

x = [1,2,3,4,5,6]
y = [45,67,33,67,12,12]
y1 = [41,60,13,66,13,13]

plt.figure(figsize =[5,3])

plt.plot(x,y,  label = "male")
plt.plot(x,y1, label = "female")
plt.legend(loc = 1)
plt.show()