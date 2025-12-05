# Now we will understand if we take data by any way either csv or anything now we will understand how to explore that data
# Exploring data in pandas means checking what your dataset contains, understanding its structure, and finding important information (like missing values, summary statistics, columns, etc.).

# Now we will understand if we take data by any way either csv or anything 
# now we will understand how to explore that data
# Exploring data in pandas means checking what your dataset contains, 
# understanding its structure, and finding important information 
# (like missing values, summary statistics, columns, etc.).

# 1. Load your dataset first:
import pandas as pd
data = pd.read_excel("SampleData.xlsx")
print(data)

# 2. See the first 5 rows (to preview data):
print(data.head())

# 3. See the last 5 rows:
print(data.tail())

# 4. Check number of rows and columns:
print(data.shape)

# 5. List all column names:
print(data.columns)

# 6. Check information about data types & memory:
print(data.info())

# 7. Summary statistics for numerical columns:
print(data.describe())

# 8. Check for missing values:
print(data.isnull().sum())

# 9. See unique values in a column (example column: Age)
print(data["Age"].unique())

# Count of unique values:
print(data["Age"].nunique())

# 10. Check frequency of each value:
print(data["Age"].value_counts())

# 11. Sort the data (sorting by Age column)
print(data.sort_values("Age"))

