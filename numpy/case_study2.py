# Case Study 2: Problem Statement Using the car_crashes dataset:
# 1. Create a NumPy array of total crashes from the dataset. (2 M) 
# 2. Create a Series for alcohol-related crashes (alcohol). (5 M) 
# 3. Check for missing values and fill missing entries in not_distracted using the column mean. (5 M) 
# 4. Select all rows where speeding rate is greater than median. (5 M) 
# 5. Plot a scatter plot of alcohol vs speeding. (8 M) 

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
car_crashes = sns.load_dataset("car_crashes")
print(car_crashes)

# 1. Create a NumPy array of total crashes from the dataset. (2 M)  
total_crashes = car_crashes['total'].to_numpy()
print("NumPy Array - total_crashes:\n", total_crashes[:10])

# 2. Create a Series for alcohol-related crashes (alcohol). (5 M) 
alcohol_series = car_crashes["alcohol"]
print("\nAlcohol Series:\n", alcohol_series.head())

# 3. Check for missing values and fill missing entries in not_distracted using the column mean. (5 M)
missing = car_crashes.isnull().sum()
print(missing)
mean_nd = car_crashes["not_distracted"].mean()
car_crashes["not_distracted"] = car_crashes["not_distracted"].fillna(mean_nd)

# 4. Rows where speeding > median
high_speeding = car_crashes[car_crashes["speeding"] > car_crashes["speeding"].median()]
print(high_speeding)

# 5. Scatter plot: alcohol vs speeding
plt.scatter(car_crashes["speeding"], car_crashes["alcohol"])
plt.xlabel("Speeding")
plt.ylabel("Alcohol")
plt.title("Alcohol vs Speeding")
plt.show()
