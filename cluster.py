import pandas as pd
from sklearn.cluster import KMeans

df = pd.read_csv("data_preprocessed.csv")

kmeans = KMeans(n_clusters=3)
df["Cluster"] = kmeans.fit_predict(df[["PC1", "PC2"]])

with open("clusters.txt", "w") as f:
    f.write(str(df["Cluster"].value_counts()))

print("Clustering done")