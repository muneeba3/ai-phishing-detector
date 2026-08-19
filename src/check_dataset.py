import pandas as pd

DATASET_PATH = "data/raw/phiusiil.csv"


df = pd.read_csv(DATASET_PATH)

print("=" * 60)
print("DATASET INFORMATION")
print("=" * 60)

print(f"Rows: {len(df)}")
print(f"Columns: {len(df.columns)}")

print("\nLabel distribution:")
print(df["label"].value_counts())

print("\nLabel percentages:")
print(df["label"].value_counts(normalize=True) * 100)

print("\nMissing values:")
print(df.isnull().sum().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nFirst 5 URLs:")
print(df["URL"].head())