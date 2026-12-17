# case study 1 : problem statement
# using the tips dataset:
# 1. extract total_bill and tip as Numpy arrays(2m)
# 2.detect missing values in tip and total_bill(5m)
# 3.fill missing tips with the median(5m)
# 4. rank customers by tip percentage(5m)
# 5.scatter plot:total bill vs tip(8m)

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# load the tips dataset
tips=sns.load_dataset('tips')
print(tips)
print(tips.head(5))

# 1 extract total_bill and tip as Numpy arrays(2m)
total_bill_np=tips['total_bill'].to_numpy()
tip_np=tips['tip'].to_numpy()

print("NumPy array - total bill:\n",total_bill_np[:10])
print("NumPy array - tip:\n",tip_np[:10])

# 2 detect missing values in tip and total_bill(5m)
missing_total_bill=tips['tip'].isna().sum()
missing_tip=tips['tip'].isna().sum()

print("\nMisssing total_bill values:", missing_total_bill)
print("Missing tip values:",missing_tip)

# 3.fill missing tips with the median(5m
median_tip=tips['tip'].median()
tips['tip']=tips['tip'].fillna(median_tip)
print("\nmedian tip:",median_tip)
print("Missing tip values after filling:", tips['tip'].isna().sum())

# 4. Rank customers by tip percentage. (5 M)
tips['tip_percent'] = (tips['tip'] / tips['total_bill']) * 100
tips['tip_rank'] = tips['tip_percent'].rank(ascending=False)

print("\nTop 5 ranked customers by tip percentage:")

print(tips[['total_bill', 'tip', 'tip_percent', 'tip_rank']].head())

# 5.
plt.figure(figsize=(8, 6))
plt.scatter (tips['total_bill'], tips['tip'])
plt.xlabel('Total Bill ($)')
plt.ylabel('Tip ($)')
plt.title('Scatter Plot: Total Bill vs Tip')
plt.grid(True)
plt.show()