import sys
import pandas as pd

df = pd.read_csv(sys.argv[1])
df.to_csv("data_raw.csv", index=False)

print("Raw data saved")