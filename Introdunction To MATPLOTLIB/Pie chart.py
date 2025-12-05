import matplotlib.pyplot as plt

brands = ["Oneplus", "Apple", "Samsung", "Nokia", "Redmi"]
x = [22,35,30,3,10]
ex = [0,0,0,0,0.1]
# pie chart has its own colours but if we want to add colors to it we can add by using

c = ["Red","Silver","Blue","Pink","Orange"]
plt.pie(x,labels = brands, colors = c , explode =ex, shadow = True, autopct = "%d.2f") # if we want to highlight anything we use explode 
# Here we highlight redmi thats why i created a varible and give all to 0000 and redmi as 0.1
# Redmi wala part bahir sa ayaiga thoda as pieces come outside from pizza
plt.show()


#  shadow = True light light shadow will be created by using this in the graph
#  autopct = "%d.2f by using this all the values that we use above will be written the the graph as its specific position