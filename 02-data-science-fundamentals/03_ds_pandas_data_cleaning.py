import pandas as pd
import numpy as np

# Handling Missing Values
data = {
    "Name": ["Nante", "Solo", "Michelle", "Eric", "Anna"],
    "Age": [22, np.nan, 21, 24, np.nan],
    "Grade": [15, 18, np.nan, 17, 12],
    "City": ["Paris", "Lyon", np.nan, "Paris", "Marseille"]
}

df = pd.DataFrame(data)

# Check missing values
print(df.isnull())

# Count missing values in each column
print(df.isnull().sum())

# Remove rows containing missing values
cleaned_df = df.dropna()

# Remove columns containing missing values
cleaned_df = df.dropna(axis=1)

# Remove rows only when all values are missing
cleaned_df = df.dropna(how="all")

# Remove rows where Age is missing
df_cleaned = df.dropna(subset=["Age"])

# Replace missing values with 0
df_filled = df.fillna(0)

# Replace missing Age values with the mean
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Fill missing values with the previous value
df_filled = df.ffill()

# Fill missing values with the next value
df_filled = df.bfill()


# Create a sample dataset
temp = {
    "Day": [1, 2, 3, 4, 5],
    "Temperature": [20, np.nan, np.nan, 26, 28]
}

df_temp = pd.DataFrame(temp)

# Interpolate missing values
df_temp["Temperature"] = df_temp["Temperature"].interpolate()

print(df_temp)