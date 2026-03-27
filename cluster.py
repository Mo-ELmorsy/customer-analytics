import pandas as pd
from sklearn.cluster import KMeans

df = pd.read_csv("data_preprocessed.csv")

kmeans = KMeans(n_clusters=3, random_state=42)
df["Cluster"] = kmeans.fit_predict(df[["PC1", "PC2"]])

# Save cluster counts
counts = df["Cluster"].value_counts()

with open("clusters.txt", "w") as f:
    for cluster, count in counts.items():
        f.write(f"Cluster {cluster}: {count} samples\n")

print("Clustering done")