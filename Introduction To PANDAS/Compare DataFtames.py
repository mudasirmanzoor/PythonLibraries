# pandas compare DataFrames
import pandas as pd

dict = {"Fruits":["Mango", "Apples", "Banana", "Papaya"],
        "Price":[100,150,50,35],
        "Quality":[15,10,10,3]}

df1 = pd.DataFrame(dict)
print(df1)

df2 = df1.copy()

df2.loc[0, "Price"] = 120
df2.loc[1, "Price"] = 175
df2.loc[3, "Price"] = 30

# Correct column spelling: Quality (not Quantity)
df2.loc[0, "Quality"] = 12
df2.loc[1, "Quality"] = 15
df2.loc[3, "Quality"] = 5

print(df2)
# if we have similar values and i the similar columns we use there compare DataFrames and we want to comparision between the first and this just made column we use compare DataFrames
# Now here we will compare df1 with df2 
print(df1.compare(df2))

# In the output i get as self and other . Self means the previous value which was and the other means the new value currently we have