import matplotlib.pyplot as plt

days = [1,2,3,4,5,6,7]
Nop1 = [5,10,30,20,35,60,80] # Nop1 means Number of people comming in week1
Nop2 = [10,20,30,25,40,50,90]
Nop3 = [8,30,50,60,70,90,100]

# Now we want to see which part takes highest coverage

plt.stackplot(days,Nop1,Nop2,Nop3)
plt.show()