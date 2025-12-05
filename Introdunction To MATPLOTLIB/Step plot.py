# plot a step charrty using matplotlib

import matplotlib.pyplot as plt

x = ["day1", "day2", "day3", "day4", "day5"]
y = [30,25,30,20,40]

# We can also use markers at the mid
#plt.step(x,y ,where = "mid" , marker = "o")

plt.step(x,y)
plt.show()