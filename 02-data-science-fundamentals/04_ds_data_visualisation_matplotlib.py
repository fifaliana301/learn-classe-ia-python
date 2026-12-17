# Data Visualization with Matplotlib 
# Matplotlib is a Python library used to create graphs and visualize data

import matplotlib.pyplot as plt

# Monthly sales data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [1200, 1500, 1800, 1400, 2200, 2500]

products = ["Laptop", "Phone", "Tablet", "Headphones", "Keyboard"]
# sales = [12000, 8500, 5000, 3000, 2000]

grades = [
    8, 10, 12, 14, 15, 16, 18, 12, 13, 14,
    15, 17, 18, 19, 11, 10, 13, 16, 17, 20,
    9, 12, 14, 15, 16, 18, 19, 13, 14, 15
]

study_hours = [1, 2, 3, 4, 5, 6, 7, 8]
scores = [8, 10, 12, 13, 15, 16, 18, 19]

# specifies the width and height of the figure in inches
# plt.figure(figsize=(10, 5))

# Check if both lists have the same length
print("Months:", len(months))
print("Sales:", len(sales))

# Create a line plot
plt.plot(
    months,
    sales,
    color="blue",
    marker="o",
    linestyle="--",
    linewidth=2,
    label="Monthly Sales"
)

# Add chart infromation
plt.title("Monthly Sales Analysis")
plt.xlabel("Months")
plt.ylabel("Sales (Ar)")

# Add grid and legend
plt.grid(True)
plt.legend()

# Display the chart
plt.show()


"""
    Bart chart
    Usage:  Compare values across different categories.
    Ex  Sales by product, Number of students per class,...
"""

# plt.bar(products, sales, color='skyblue')
# # Add chart title and axis labels
# plt.title("Sales by Product")
# plt.xlabel("Products")
# plt.ylabel("Sales (€)")

# # Display the chart
# plt.show()

"""
   A pie chart is used to visualize the distribution (la répartition) of a set across several categories
   Ex : Breakdown (Répartition) of a company's expenses, Breakdown of sales by product,Breakdown of a budget.
"""
# plt.pie(
#     sales,
#     labels=products,
#     autopct="%1.1f%%",
#     startangle=90
# )

# # Add chart title
# plt.title("Sales Distribution by Product")

# # Keep the pie chart circular
# plt.axis("equal")

# # Display the chart
# plt.show()

"""
 A histogram helps us understand how numerical values are distributed within a dataset.
 Ex:
 - Distribution of student grades.
 - Distribution of customer ages.
"""

# plt.hist(grades, bins=5, color="lightgreen", edgecolor="black")

# plt.title("Distribution of Students' Grades")
# plt.xlabel("Grades")
# plt.ylabel("Number of Students")

# plt.show()

"""
 A scatter plot (Nuage de points) allows you to see whether two numerical variables appear to vary together.

    Ex:
    - The relationship between study hours and grades.
    - The relationship between price and quantity sold.
    - The relationship between age and income.
    - The relationship between training time and athletic performance.
"""
# plt.scatter(study_hours, scores, color="purple", marker="o")

# plt.title("Relationship Between Study Hours and Grades")
# plt.xlabel("Study Hours")
# plt.ylabel("Exam Grades")

# plt.show()

"""
  A box plot allows you to analyze the distribution of a numerical variable by displaying, in particular:
    - The median.
    - The first quartile (Q1).
    - The third quartile (Q3).
    - The spread of the values.
    - Any outliers.
    Ex:
    - Comparing grades across several classes.
    - Analyzing the distribution of salaries.
    - Comparing prices across several product categories.
    - Identifying unusually high or low sales figures.
"""

# # Exam grades for three different classes
# class_a = [10, 12, 13, 14, 15, 16, 17, 18, 19]
# class_b = [8, 9, 10, 11, 12, 13, 14, 15, 16]
# class_c = [12, 14, 15, 16, 17, 18, 19, 20, 35]

# # Group grades for comparison
# classes = [class_a, class_b, class_c]

# # Create a box plot to compare grade distributions
# plt.boxplot(classes, tick_labels=["Class A", "Class B", "Class C"])

# # Add chart title and axis labels
# plt.title("Grade Distribution by Class")
# plt.xlabel("Classes")
# plt.ylabel("Grades")

# # Display the chart
# plt.show()