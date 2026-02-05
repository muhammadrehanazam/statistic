import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# 1. Create a dataset: Jacket weights in grams
data = [950, 980, 1000, 1000, 1020, 1050, 1100, 1250] # 1250 is a slight outlier

# 2. Calculate Concepts
mean = np.mean(data)
median = np.median(data)
mode = stats.mode(data, keepdims=True).mode[0]
std_dev = np.std(data)
variance = np.var(data)

print(f"Mean: {mean}, Median: {median}, Mode: {mode}")
print(f"Standard Deviation: {std_dev:.2f}, Variance: {variance:.2f}")

# 3. Visualization
plt.figure(figsize=(10, 6))
sns.histplot(data, kde=True, color='skyblue', bins=6)

# Add vertical lines for central tendency
plt.axvline(mean, color='red', linestyle='--', label=f'Mean: {mean}')
plt.axvline(median, color='green', linestyle='-', label=f'Median: {median}')
plt.axvline(mode, color='purple', linestyle=':', label=f'Mode: {mode}')

plt.title("Jacket Weight Distribution (Central Tendency)")
plt.xlabel("Weight (grams)")
plt.legend()
plt.show()