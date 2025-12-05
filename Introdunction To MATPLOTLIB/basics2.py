# This is how we made the graph of excel file of (SampleData.xlsx) using MATPLOTLIB

import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_excel("sampleData.xlsx")
df = pd.DataFrame(data)
plt.bar(df["Name"], df["Age"])
plt.xlabel("Names Of The Students")  # it shows us what x side or x-axis contains
plt.ylabel("Marks Of The Students", fontsize = 17)  # it will show us what y side contains or y-axis contains... fontsize = 17 will change the font size of popularity
plt.title("Graph Of The Student Simple Data : ", fontsize = 20)  # It will give tittle to to the graph... fontsize = 20 will change the font size

plt.show()
