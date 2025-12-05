# sub plot matplotlit

import matplotlib.pyplot as plt

# First subplot
plt.subplot(2,1,1)  # 2 rows, 1 column, first subplot
x1 = [1,2,3,4,5]
y1 = [10,20,30,40,50]
plt.plot(x1, y1)
plt.title("First Plot")

# Second subplot
plt.subplot(2,1,2)  # 2 rows, 1 column, second subplot
x2 = [5,6,7,8,9]    # <-- no ()
y2 = [67,50,66,56,82]
plt.plot(x2, y2)
plt.title("Second Plot")

plt.tight_layout()
plt.show()

