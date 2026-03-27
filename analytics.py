import pandas as pd

df = pd.read_csv("data_preprocessed.csv")

with open("insight1.txt", "w") as f:
    f.write(f"Average PC1: {df['PC1'].mean()}")

with open("insight2.txt", "w") as f:
    f.write(f"Most common segment: {df['Segment'].value_counts().idxmax()}")

print("Insights generated")