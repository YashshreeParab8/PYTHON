# Import the libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the Iris dataset (needs internet the first time)
df = sns.load_dataset("iris")

# ---------- Q1: NumPy array ----------
sepal_length = df["sepal_length"].to_numpy()
print("First five elements:", sepal_length[:5])
print("Shape:", sepal_length.shape)

# ---------- Q2: Filtering with Pandas ----------
filtered = df[df["petal_length"] > 4.5]
print("\nFiltered records:")
print(filtered.to_string())
print("\nFlowers of each species in filtered data:")
print(filtered["species"].value_counts())

# ---------- Q3: Statistics with NumPy ----------
columns = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
data = df[columns].to_numpy()

stats = pd.DataFrame(
    {
        "Mean": np.mean(data, axis=0),
        "Median": np.median(data, axis=0),
        "Std Dev": np.std(data, axis=0),
    },
    index=columns,
)
print("\nStatistical summary:")
print(stats)

# ---------- Species-wise analysis ----------
grouped = df.groupby("species")
species_avg = grouped[columns].mean()
print("\nSpecies-wise averages:")
print(species_avg)

highest = species_avg["petal_length"].idxmax()
print("\nSpecies with highest average petal length:", highest)

# ---------- Q4: Bar graph ----------
avg_petal = df.groupby("species")["petal_length"].mean()

plt.bar(avg_petal.index, avg_petal.values, color=["red", "green", "blue"])
plt.title("Average Petal Length of Iris Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length (cm)")
plt.show()