"""
 Exploratory Data Analysis (EDA) : This is an important step in data science that involves exploring, understanding, and analyzing a dataset 
 before beginning to build a machine learning model or conducting an in-depth analysis.
 
 Step in EDA:
  - Data Cleaning
  - Data Transormation
  - Aggregation and Filtering
  Identifying Patterns, Trends (tendances), and Correlations
  Summary Startistics, Visual Insights (analyses visuelles),an Hypothesis Generation (formulation d'hypothèses)
  
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Task 1: Perform Data Cleaning, Aggregation, and Filering
df = pd.read_csv("../files/data/titanic.csv")

# Inspect Data
print(df.info())
print(df.describe())

# Handle missing values
df["age"] = df["age"].fillna(df["age"].median())
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])

# Remove duplicates
df = df.drop_duplicates()

# Filter data: Passengers in first class
first_class = df[df["pclass"] == 1]
print("First Class Passengers: \n", first_class.head())

# Task 2 : Generate Visualizations to Illustrate Key Insights

# Bar chart: Survival rate (taux) by class
# survival_by_class = df.groupby("pclass")["survived"].mean()
# survival_by_class.plot(kind="bar", color="skyblue")
# plt.title("Survival Rate by class")
# plt.ylabel("Survival Rate")
# plt.show()

# Histogram: Age distribution
# sns.histplot(df["age"], kde=True, bins=20, color="blue")
# plt.title("Age distribution")
# plt.xlabel("Age")
# plt.ylabel("Frequency")
# plt.show()

# Scatter Plot: Age vs Fare (tarifs en transports )
plt.scatter(df["age"], df["fare"], alpha=0.5, color="green")
plt.title("Age vs Fare")
plt.xlabel("Age")
plt.ylabel("Fare")
plt.show()

# Task 3: Identify and Interpret Patterns or Anomalies

# Task 4: Summarize Findings in a Raport
"""
  Here's how to create a report like a real data scientist
  
  Titanic Dataset EDA Report
  1. Overview
   - Dataset contains 891 rows and 12 columns
   - Missing values handled for "age" (filled with median) and "embarked" (filled with mode)
   
  2. Key Insights:
     - Survival rates are highest for first-class passengers (62%) and lowesr for third-class customers(24%)
     - Majority of passenger are aged between 20 - 40 years
     - A positive correlation exists between fare and survival
     
  3. Visual Insights:
  - Screenshots 
"""
