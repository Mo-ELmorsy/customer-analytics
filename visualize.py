import pandas as pd
import matplotlib
matplotlib.use('Agg')  # مهم جدًا داخل Docker
import matplotlib.pyplot as plt

df = pd.read_csv("data_preprocessed.csv")

# Histogram
df["PC1"].hist()
plt.savefig("hist.png")
plt.clf()

# Scatter
plt.scatter(df["PC1"], df["PC2"])
plt.savefig("scatter.png")
plt.clf()

print("Plots done")