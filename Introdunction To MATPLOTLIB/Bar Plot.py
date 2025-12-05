# in this we will understand how Bar plot (chart) is created

import matplotlib.pyplot as plt

x = ["Part1", "Part2", "Part3", "Part4", "Part5"]
y = [98, 67, 88, 95, 88]

# if we want all the graph plots should contain differnt colour no one chould contain one colour
# all should have different colours we will use
# we will simply create an colour varible

colors = ["red","green","yellow","blue","orange"]

plt.bar(x, y, color = colors, edgecolor = "Black")   # this will give every bar a different color

# plt.bar(x, y,)   # ❌ removed because it was overwriting the colored graph

plt.xlabel("Parts of Harry Potter")  # it shows us what x side or x-axis contains
plt.ylabel("Popularity", fontsize = 17)  # it will show us what y side contains or y-axis contains... fontsize = 17 will change the font size of popularity
plt.title("Popularity of Different Parts of Harry Potter", fontsize = 20)  # It will give tittle to to the graph... fontsize = 20 will change the font size

plt.show()

# if we want to change the colour of graph completly to red we will use:
# plt.bar(x, y, color = "red")

