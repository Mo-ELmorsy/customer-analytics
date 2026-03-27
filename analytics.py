import pandas as pd
import os

df = pd.read_csv("data_preprocessed.csv")

# Insight 1
with open("insight1.txt", "w") as f:
    f.write(f"Average PC1: {df['PC1'].mean()}")

# Insight 2
with open("insight2.txt", "w") as f:
    f.write(f"Most common segment: {df['Segment'].value_counts().idxmax()}")

# Insight 3
with open("insight3.txt", "w") as f:
    f.write(f"Max PC1: {df['PC1'].max()}")

print("Insights generated")

# Call next step
os.system("python visualize.py data_preprocessed.csv")