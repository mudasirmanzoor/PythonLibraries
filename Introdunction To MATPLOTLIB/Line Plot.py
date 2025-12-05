# we will take an example of resturant which has a days = x and how many comes per daya = y

import matplotlib.pyplot as plt 

x = ["Day1", "Day2" , "Day3" , "Day4" , "Day5"]
y = [300,420,250,230,400]

plt.plot(x,y , marker = "o", ls = "--", color = "green" , label = "Week1")  # marker = o means it will show the points / edges at line
plt.legend()
plt.show()

# ls = "--" it will make the line as Dotted
# label = "Week1" it will create an week type design on right side
