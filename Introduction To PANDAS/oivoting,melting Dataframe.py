# Pivoting and Melting Dataframes in pandas.
# Pivoting means converting rows into columns.
# Melting is the opposite of pivoting.it converts columns into rows.

import pandas as pd

dict = {"Keys":["k1","k2","k1","k2"],
        "Names":["john", "Ben", "David","Peter"],
        "Houses":["red","blue","green","red"]}

df = pd.DataFrame(dict)
print(df)

# Now here we want keys to became index of the first column and names to became the columns and houses to became the values
# # Now for this we will do the following

print(df.pivot("Keys", "Names" , "Houses"))
# This was all about the pivorting 




# Now we will Discuss about the Melting

import pandas as pd

dict = {"Grades":["3rd","8th","9th","8th"],
        "Names":["john", "Ben", "David","Peter"],
        "Houses":["red","blue","green","red"]}

df = pd.DataFrame(dict)
print(df)

melted = pd.melt(df, id_vars=["Names"], value_vars=["Houses"])
print(melted)
