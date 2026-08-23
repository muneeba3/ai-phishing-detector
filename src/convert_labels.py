import pandas as pd

INPUT_FILE = "data/processed/phiusiil_clean.csv"
OUTPUT_FILE = "data/processed/phiusiil_ml.csv"


def main():

    print("Loading cleaned dataset...")

    df = pd.read_csv(INPUT_FILE)

    print("\nOriginal labels:")
    print(df["label"].value_counts())

    # Original PhiUSIIL:
    # 1 = legitimate
    # 0 = phishing
    #
    # Our project:
    # 0 = legitimate
    # 1 = phishing

    df["label"] = df["label"].map({
        1: 0,
        0: 1
    })

    print("\nConverted labels:")
    print(df["label"].value_counts())

    df.to_csv(OUTPUT_FILE, index=False)

    print(f"\nSaved ML dataset to:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    main()