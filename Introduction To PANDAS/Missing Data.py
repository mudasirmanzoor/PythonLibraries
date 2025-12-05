# Working with missing data in pandas [Null values]
# Missing values are empty places in your dataset

import pandas as pd
# Pandas shows them as:
# 1. NaN   (Not a Number)
# 2. None
# 3. Null

# How to Work With Missing Data in Pandas:
# 1. Check missing values
data = pd.read_excel("SampleData.xlsx")
print(data)

pd.isnull() # if it Shows True = missing, False = not missing.

# 2. Count missing values in each column
pd.isnull().sum()

# 3. Check total missing values in entire dataset
pd.isnull().sum().sum()

# 4. Show only rows with missing values
pd[data.isnull().any(axis=1)]

# Fixing Missing Data
# There are two main methods:

# Method 1. Remove (drop) missing values
# a. Remove rows with missing values:
data = pd.dropna()
# b. Remove columns with missing values:
data = pd.dropna(axis=1)

# Method 2. Fill missing values with some value there are many ways to fill mising value with some value
# a. Fill missing values with 0:
data = pd.fillna(0)

# b. Fill missing values with a specific value:
data = pd.fillna("Unknown")

# c. Fill missing Age with average age:
pd["Age"] = pd["Age"].fillna(pd["Age"].mean())

# d. Fill using median:
pd["Age"] = pd["Age"].fillna(pd["Age"].median())

# e. Fill using most common value (mode):
pd["City"] = pd["City"].fillna(pd["City"].mode()[0])


