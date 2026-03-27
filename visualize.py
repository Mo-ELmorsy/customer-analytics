import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

df = pd.read_csv("data_preprocessed.csv")

# Create one figure
plt.figure(figsize=(10, 6))

# Histogram
plt.subplot(1, 2, 1)
df["PC1"].hist()
plt.title("Histogram PC1")

# Heatmap
plt.subplot(1, 2, 2)
sns.heatmap(df[["PC1", "PC2"]].corr(), annot=True)
plt.title("Correlation Heatmap")

# Save ONE required file
plt.tight_layout()
plt.savefig("summary_plot.png")

print("Plots saved")

# Call next step
os.system("python cluster.py data_preprocessed.csv")