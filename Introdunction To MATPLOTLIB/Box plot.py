import matplotlib.pyplot as plt

data = [1,2,3,4,10,20,30,40]
plt.boxplot(data)
plt.show()

# box plot mai hum 5 cheezy count krty hai
# 1.Min count (jo hum lower fence say niklty hai)
# 2. Max count (jo hum upper fence say niklty hai)

#We also have 2 quatiles
# 1. Q1 which is at 25%
# 2. Q2 which is at 75%

# Another thing we have is median it means sum of all the values divided by total number of values

# if we have to find q1 we will do :
# Q1 = 25/100 * (number of elemeents we have + 1)

#  if we have to find Q3 we will do :
#  Q3 = 75/100*(Number of elements + 1) 