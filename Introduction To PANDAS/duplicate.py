# Handling Duplicate data in pandas
# Handling duplicate data in pandas is very important when cleaning your dataset.
# Here are the most useful and easy-to-understand methods
import pandas as pd
# 1. Find duplicate rows
df.duplicated()


# This returns True/False for each row.

# 2. Count total duplicates
df.duplicated().sum()

# 3. Show only the duplicate rows
df[df.duplicated()]

# 4. Drop (remove) duplicate rows

# Remove duplicates and keep the first occurrence:

df = df.drop_duplicates()


# Remove duplicates and keep the last occurrence:

df = df.drop_duplicates(keep="last")


# Remove duplicates and drop all duplicated rows (keep none):

df = df.drop_duplicates(keep=False)

# 5. Remove duplicates based on specific column(s)
# Example: Remove duplicates based on the "Name" column
df = df.drop_duplicates(subset=["Name"])

# Example: Based on multiple columns
df = df.drop_duplicates(subset=["Name", "Age"])

# 6. Keep duplicates in a new dataframe (if needed)
duplicates_data = df[df.duplicated()]

# 7. Mark duplicate rows
df["is_duplicate"] = df.duplicated()
 





# Summary in One Line

# Find duplicate rows = df.duplicated()
# Count duplicates = df.duplicated().sum()
# Show duplicates only = df[df.duplicated()]
# Remove duplicates = df.drop_duplicates()
# Remove duplicates based on a column = df.drop_duplicates(subset=["Name"])