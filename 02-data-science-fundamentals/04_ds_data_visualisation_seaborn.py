"""Data Visualization with  Seaborn
   Seaborn is a Python data visualization library built on top of Matplotlib
   Common Seaborn Plots
    - Heatmap (Carte de chaleur)
    - Pairplot (Matrice de relations)
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Create a dataset
data = {
    "Math": [15, 18, 12, 14, 17, 10, 19, 16],
    "Python": [16, 19, 13, 15, 18, 11, 20, 17],
    "English": [12, 14, 16, 13, 15, 18, 11, 14],
    "Science": [14, 17, 11, 13, 16, 10, 18, 15]
}

df = pd.DataFrame(data)

# Calculate the correlation matrix
correlation = df.corr()

# Create a heatmap
sns.heatmap(
    # df,
    correlation,
    annot=True,
    cmap="coolwarm",
    linewidths=0.5,
    fmt=".2f"
)

# sns.pairplot(df)

# Customize the chart
plt.title("Students Grades Correlation")
plt.tight_layout()

# Display the chart
plt.show()
