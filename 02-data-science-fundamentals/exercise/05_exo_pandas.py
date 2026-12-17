import pandas as pd

# Exerice 1: Load and Explore a Sample Dataset
df = pd.read_csv("../files/data/iris.csv")

#Explore structure data
# print("First 5 rows: \n", df.head())
# print("Lats 5 rows: \n", df.tail())
# print("Discribe \n", df.describe())

# Exerice 2: Select Specific Columns and Filter Rows

selected_columns_specific = df[["species","sepal_length"]]
print("Selected Columns: \n", selected_columns_specific)


filtered_rows = df[(df["sepal_length"] > 5.0) & (df["species"] == "setosa")]
print("Filterred :\n", filtered_rows)

#Saving Filter
filtered_rows.to_csv("../files/data/filtered_iris.csv", index=False)
print("Filtered data saved successfully.")