import numpy as np
import pandas as pd

# Student names and marks
names = ["Amit", "Rahul", "Sneha", "Priya", "Rohan"]
marks = np.array([75, 90, 85, 65, 95])

# Calculations
print("Mean Marks:", np.mean(marks))
print("Median Marks:", np.median(marks))
print("Maximum Marks:", np.max(marks))
print("Minimum Marks:", np.min(marks))

# Create DataFrame
df = pd.DataFrame({
    "Name": names,
    "Marks": marks
})

# Students scoring more than 80
print("\nStudents scoring above 80:")
print(df[df["Marks"] > 80])
