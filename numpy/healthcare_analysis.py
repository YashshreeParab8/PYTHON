import numpy as np
# columns: patient 1, patient2 and patient3
# row: three illstrative timings readings of heart

heart_rate=np.array([
    [72,80,85],
    [76,72,84],
    [82,85,90]
])
print(heart_rate)

# average heart rate
print(heart_rate.mean(axis=0))

# highest rate of each patient
print(heart_rate.max(axis=0))

# readings above threshold 80
print(heart_rate>80)