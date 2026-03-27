import pandas as pd
import os
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# Read data
df = pd.read_csv("data_raw.csv")

# -------------------------
# Data Cleaning
# -------------------------
df.drop_duplicates(inplace=True)
df.fillna(df.mean(numeric_only=True), inplace=True)

# Drop ID column if exists
if "CustomerID" in df.columns:
    df.drop(columns=["CustomerID"], inplace=True)

# -------------------------
# Encoding
# -------------------------
df = pd.get_dummies(df, drop_first=True)

# -------------------------
# Scaling
# -------------------------
scaler = StandardScaler()
scaled = scaler.fit_transform(df)

# -------------------------
# PCA (Dimensionality Reduction)
# -------------------------
pca = PCA(n_components=2)
data = pca.fit_transform(scaled)

df_new = pd.DataFrame(data, columns=["PC1", "PC2"])

# -------------------------
# Discretization
# -------------------------
df_new["Segment"] = pd.qcut(df_new["PC1"], 3, labels=["Low", "Medium", "High"])

# Save
df_new.to_csv("data_preprocessed.csv", index=False)
print("Preprocessing done")

# Call next step
os.system("python analytics.py data_preprocessed.csv")