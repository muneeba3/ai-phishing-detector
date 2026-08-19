import pandas as pd

DATASET_PATH = "data/raw/phiusiil.csv"

df = pd.read_csv(DATASET_PATH)

print("=" * 70)
print("FEATURE SUMMARY")
print("=" * 70)

for i, column in enumerate(df.columns, start=1):
    print(f"{i:2}. {column}")

print("\n" + "=" * 70)
print("DATA TYPES")
print("=" * 70)

print(df.dtypes)

print("\n" + "=" * 70)
print("SAMPLE DATA")
print("=" * 70)

print(df.head(3).T)