
import pandas as pd
from pathlib import Path

# Locate the raw data folder
DATA_PATH = Path("data/raw")

# Find all CSV files
csv_files = list(DATA_PATH.glob("*.csv"))

print("Total CSV files found:", len(csv_files))

if not csv_files:
    print("No CSV files found. Check your data/raw folder.")
    
else:
    for file in csv_files:
        print("\n" + "=" * 60)
        print("DATASET:", file.name)
        print("=" * 60)

        try:
            df = pd.read_csv(file)

            # Dataset dimensions
            print("\nShape:")
            print(df.shape)

            # Column data types
            print("\nData Types:")
            print(df.dtypes)

            # First five records
            print("\nFirst 5 Rows:")
            print(df.head())

            # Check missing values
            print("\nMissing Values:")
            print(df.isnull().sum())

            # Check duplicate records
            print("\nDuplicate Rows:", df.duplicated().sum())

        except Exception as e:
            print("Error loading", file.name, ":", e)
