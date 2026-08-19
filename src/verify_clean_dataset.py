import pandas as pd

DATASET_PATH = "data/processed/phiusiil_clean.csv"


def main():

    df = pd.read_csv(DATASET_PATH)

    print("=" * 60)
    print("CLEAN DATASET VERIFICATION")
    print("=" * 60)

    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")

    print("\nColumns:")
    for column in df.columns:
        print(f" - {column}")

    print("\nMissing values:")
    print(df.isnull().sum().sum())

    print("\nDuplicate URLs:")
    print(df["URL"].duplicated().sum())

    print("\nLabel distribution:")
    print(df["label"].value_counts())

    print("\nSample:")
    print(df.head(3))


if __name__ == "__main__":
    main()