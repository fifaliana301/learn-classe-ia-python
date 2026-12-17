# Pandas is a Python library used to analyze and manipulate data.

# Series: A one-dimensional structure that stores data with labels (index).

# DataFrame: A two-dimensional structure that stores data in rows and columns. ex : Table Excel

import pandas as pd

grades = pd.Series([12,15,18,10,9,11])

# Display the Series
print(grades)

# Series with index 

series = pd.Series([12,10,9,14,6] , index=["a","b","c","d","f"])
print(series)

# Create a DataFrame
data = {
    "Name": ["Nante", "Solo", "Michelle", "Eric"],
    "Age": [22, 29, 26, 24],
    "Grade": [15, 18, 14, 17]
}

df = pd.DataFrame(data)
print("Data frame \n", df)

# Loadin Data From csv, Excel , and Other Sources
# Common Data Loading Methods : From csv , From Excel, from a dictionary
# Saving Data
# Basic DataFrame Operations 

# Vieving Data

# Display the first rows
print(df.head())

# Display the last rows
print(df.tail())

# Display general information
df.info()

# Display statistical information
print(df.describe())

print(df[df["Age"] > 25])

#Selcting and Indexing
print(df.iloc[0])
print(df.iloc[:, 0])

# Ex get element at columns
print(df.loc[: , "Name"])
