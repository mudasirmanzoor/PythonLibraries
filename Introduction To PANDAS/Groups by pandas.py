# we will summarize the data by using Group By in Pandas
# groupby() in pandas is used to group your data based on one or more columns and then perform operations on each group, like sum, mean, count, etc.
# Think of it as:
# Split → Apply → Combine
# Split the data into groups
#nApply some function on each group (sum, mean, etc.)
# Combine the result

import pandas as pd 
data = pd.read_excel("SampleData.xlsx")
data = data.rename(columns={"Marks": "Score"})
mean_score = data.groupby("City")["Score"].mean()

# Group by one column and get mean, max, min, count

# Mean Score by City
mean_score = data.groupby("City")["Score"].mean()
print(mean_score)

# Count of students in each City
count_students = data.groupby("City")["Name"].count()
print(count_students)

# Group by and apply multiple aggregations
agg_data = data.groupby("City")["Score"].agg(["sum", "mean", "max", "min", "count"])
print(agg_data)


