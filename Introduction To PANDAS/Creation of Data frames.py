import pandas as pd

data = {
    "Name": ["john", "peter", "lisa"],
    "Age": [25, 28, 31],
    "salery": [3000, 5000, 6000]
}

df = pd.DataFrame(data)
print(df)

# if we want to read our data as csv file we will do

data = pd.read_csv("file name")  #df = pd.read_csv("filename.csv")
print(data)

# if we want to read our data as excel file we wil do

data = pd.read_excel("file name")
print(data)

# There are several ways to read data in Pandas depending on the file format:

# 1. Read CSV file

import pandas as pd
df = pd.read_csv("file.csv")

# 2. Read Excel file (.xlsx, .xls)
df = pd.read_excel("file.xlsx")

# 3. Read Text file (.txt)
df = pd.read_table("file.txt")

# 4. Read JSON file
df = pd.read_json("file.json")

