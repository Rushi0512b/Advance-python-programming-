
import numpy as np
import pandas as pd

# Employee details
names = ["Amit", "Rahul", "Sneha", "Priya", "Rohan"]
salary = np.array([45000, 65000, 75000, 55000, 85000])

# Salary calculations
print("Average Salary:", np.mean(salary))
print("Maximum Salary:", np.max(salary))
print("Minimum Salary:", np.min(salary))

# Create DataFrame
df = pd.DataFrame({
    "Employee": names,
    "Salary": salary
})

# Employees earning above 60000
print("\nEmployees earning above 60000:")
print(df[df["Salary"] > 60000])
