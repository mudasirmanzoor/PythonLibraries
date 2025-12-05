# pandas compare DataFrames
import pandas as pd

dict = {"Fruits":["Mango", "Apples", "Banana", "Papaya"],
        "Price":[100,150,50,35],
        "Quality":[15,10,10,3]}

df = pd.DataFrame(dict)
print(df)