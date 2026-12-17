import pandas as pd

data = {
    "Product": ["Laptop", "Phone", "Laptop", "Tablet", "Phone",
                "Tablet", "Laptop", "Phone"],
    "Category": ["Electronics", "Electronics", "Electronics",
                 "Electronics", "Electronics", "Electronics",
                 "Electronics", "Electronics"],
    "City": ["Paris", "Lyon", "Paris", "Marseille",
             "Lyon", "Paris", "Marseille", "Paris"],
    "Quantity": [2, 5, 3, 4, 6, 2, 1, 3],
    "Price": [1000, 500, 1000, 300, 500, 300, 1000, 500]
}

df = pd.DataFrame(data)

# Calculate total sales
df["Total"] = df["Quantity"] * df["Price"]

# print(df)

# Calculate the total sales
total_sales = df["Total"].sum()
# print(total_sales)

# Calculate the total quantity sold
# print(df["Quantity"].sum())

# Caluclate the average sales
average_sales = df["Total"].mean()
# print(average_sales)

# Count occurrences of each product
print(df["Product"].value_counts())

# anthor methode : count() , median(), min(), max(), std(), var() : variance

"""
agg() allows you to apply multiple aggregation functions to one or more columns
Calculate multiple statistics on Total
"""

result = df["Total"].agg(["sum", "mean", "min", "max", "count"])

# print("Aggregation, multiple stats: \n", result)

# Calculate statistics for multiple columns
statistics_multiple_columns = df[["Quantity", "Total"]].agg(
    ["sum", "mean", "min", "max"]
)

# print("statistics for multiple columns : \n", statistics_multiple_columns)

# Apply different aggregation functions to each column
different_agg_each_column = df.agg({
    "Quantity": "sum",
    "Price": "mean",
    "Total": "max"
})


# The `groupby()` function allows you to group data by one or more columns in order to perform calculations on each group.

# Group sales by city
group_sales_city = df.groupby("City")["Total"].sum()

# Group sales by city and product
result_grouped = df.groupby(["City", "Product"])["Total"].sum()
result_grouped_add_column = df.groupby(["City", "Product"])["Total"].sum().reset_index()

# print(result_grouped_add_column)

# Calculate multiple statistics by city
multiple_static_grouped = df.groupby("City")["Total"].agg(["sum","mean","min", "max","count"])
multiple_agrega = df.groupby("City").agg({"Total": ["sum","mean","min", "max","count"]})

# print("multiple agregation 1 : \n",multiple_static_grouped)
# print("multiple agregation 2: \n", multiple_agrega)

# Group data by city and calculate multiple statistics
result = df.groupby("City").agg({
    "Quantity": "sum",
    "Price": "mean",
    "Total": ["sum", "mean", "max"]
})

# filter() – Filtrer les groupes
filter_resulat = df.groupby("City").filter(
    lambda group: group["Total"].sum() > 3000
)

# Calculate total sales for each city
df["city_total_sales"] = df.groupby("City")["Total"].transform("sum")

print(df[["Product", "City", "Total", "city_total_sales"]])