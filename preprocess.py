import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

df = pd.read_csv("data_raw.csv")

# cleaning
df.drop_duplicates(inplace=True)

# drop id
if "CustomerID" in df.columns:
    df.drop(columns=["CustomerID"], inplace=True)

# encoding
df = pd.get_dummies(df, drop_first=True)

# scaling
scaler = StandardScaler()
scaled = scaler.fit_transform(df)

# PCA
pca = PCA(n_components=2)
data = pca.fit_transform(scaled)

df_new = pd.DataFrame(data, columns=["PC1", "PC2"])

# discretization
df_new["Segment"] = pd.qcut(df_new["PC1"], 3, labels=["Low", "Medium", "High"])

df_new.to_csv("data_preprocessed.csv", index=False)

print("Preprocessing done")