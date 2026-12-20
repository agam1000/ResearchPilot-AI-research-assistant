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

def chunk_text(text, chunk_size=180, overlap=30):
    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size

        chunk = " ".join(words[start:end])
        chunks.append(chunk)

        if end >= len(words):
            break

        start = end - overlap

    return chunks