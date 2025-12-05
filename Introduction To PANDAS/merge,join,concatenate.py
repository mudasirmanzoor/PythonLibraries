# Merge,Join And Concatenate in Pandas

import pandas as pd

data1 = {"Emp Id":["E01", "E02", "E03", "E04", "E05", "E06"],
         "Names":["Ram","Shyam","Rahul","Vishal","Ravi","John"],
         "Age":[34,56,23,44,32,30]}

data2 = {"Emp Id":["E01", "E02", "E03", "E04", "E05", "E06"],
        "Salery": [4500,5600,3400,5000,3600,6200]}

df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)

print(df1)
print()
print(df2)
print()

# Now first we will do Merge

print(pd.merge(df1,df2, on = "Emp Id")) # we write here Emp Id because we merge here on the base of a common thing that is emp id which is common both in two groups 
# Emp Id is our unique column here thats why we do merge on the basis of Emp Id


# Now we will do Concatenate
import pandas as pd 
data3 = {"Emp Id":["E01", "E02", "E03", "E04", "E05", "E06"],
         "Names":["Ram","Shyam","Rahul","Vishal","Ravi","John"],
         "Age":[34,56,23,44,32,30]}

data4 = {"Emp Id":["E07", "E08", "E09", "E10", "E11", "E12"],
         "Names":["Bittu","Chintu","Pappu","Chotu","Rajesh","Jobin"],
         "Age":[34,56,23,44,32,30]}

df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)

print(pd.concat([df1,df2]))