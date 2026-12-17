import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('../files/data/iris.csv')

# Calculate correlation matrix
# correlation_matrix = df.corr() # ValueError: could not convert string to float: 'setosa'
# del df['setosa']

# correlation_matrix = df.corr(numeric_only=True)

numeric_df = df.select_dtypes(include="number")
correlation_matrix = numeric_df.corr()


# plot headtmap
sns.heatmap(
    correlation_matrix, 
    annot=True,
    cmap="coolwarm",
    linewidths=0.5,
    fmt=".2f"
)
plt.title("Correlation Heatmap - Iris Dataset")
plt.show()
