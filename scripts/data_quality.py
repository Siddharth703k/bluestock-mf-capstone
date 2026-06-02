import pandas as pd
from pathlib import Path

print("=" * 60)
print("DATA QUALITY SUMMARY")
print("=" * 60)

for file in Path("data/raw").glob("*.csv"):

    try:
        df = pd.read_csv(file)

        print(f"\n{file.name}")
        print("-" * 40)
        print("Rows:", len(df))
        print("Columns:", len(df.columns))
        print("Missing Values:", df.isnull().sum().sum())
        print("Duplicate Rows:", df.duplicated().sum())

    except Exception as e:
        print(f"Error reading {file.name}: {e}")