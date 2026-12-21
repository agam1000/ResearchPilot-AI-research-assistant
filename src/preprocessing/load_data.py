import pandas as pd
import os

DATA_PATH = "data/papers"

csv_files = [
    file for file in os.listdir(DATA_PATH)
    if file.endswith(".csv")
]

print("CSV files:", csv_files)

df = pd.read_csv(os.path.join(DATA_PATH, csv_files[0]))

print(df.head())
print(df.columns.tolist())
print(df.shape)

