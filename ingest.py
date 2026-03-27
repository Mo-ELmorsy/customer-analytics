import sys
import pandas as pd
import os

# Read dataset
df = pd.read_csv(sys.argv[1])

# Save raw data
df.to_csv("data_raw.csv", index=False)
print("Raw data saved")

# Call next step
os.system("python preprocess.py data_raw.csv")