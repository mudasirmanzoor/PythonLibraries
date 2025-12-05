# Column Transfiormation in pandas

import pandas as pd

# Step 1: Load the Excel file
data = pd.read_excel("SampleData.xlsx")

# Step 2: Show original data
print("Original Data:")
print(data)

# --------------------- COLUMN TRANSFORMATIONS ----------------------

# 1. Select a single column 
print("\nNames Column:")
print(data["Name"])

# 2. Rename column 'Marks' to 'Score'
data = data.rename(columns={"Marks": "Score"})
print("\nAfter Renaming Marks → Score:")
print(data)

# 3. Add a new column called 'Passed'
data["Passed"] = ["Yes", "Yes", "Yes", "Yes"]
print("\nAfter Adding 'Passed' Column:")
print(data)

# 4. Increase all scores by 5
data["Score"] = data["Score"] + 5
print("\nAfter Increasing Score:")
print(data)

# 5. Convert all city names to uppercase
data["City"] = data["City"].str.upper()
print("\nAfter Converting City to Uppercase:")
print(data)

# 6. Drop the Age column
data = data.drop("Age", axis=1)
print("\nAfter Dropping Age Column:")
print(data)



