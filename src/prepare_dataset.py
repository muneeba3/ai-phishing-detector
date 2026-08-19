import pandas as pd
from pathlib import Path


INPUT_FILE = "data/raw/phiusiil.csv"
OUTPUT_FILE = "data/processed/phiusiil_clean.csv"


SELECTED_FEATURES = [
    "URLLength",
    "DomainLength",
    "IsDomainIP",
    "NoOfSubDomain",
    "HasObfuscation",
    "NoOfObfuscatedChar",
    "ObfuscationRatio",
    "NoOfLettersInURL",
    "LetterRatioInURL",
    "NoOfDegitsInURL",
    "DegitRatioInURL",
    "NoOfEqualsInURL",
    "NoOfQMarkInURL",
    "NoOfAmpersandInURL",
    "NoOfOtherSpecialCharsInURL",
    "SpacialCharRatioInURL",
    "IsHTTPS",
]


def main():

    print("Loading dataset...")

    df = pd.read_csv(INPUT_FILE)

    print(f"Original dataset: {df.shape}")

    # Keep URL for later analysis
    columns_to_keep = ["URL"] + SELECTED_FEATURES + ["label"]

    df = df[columns_to_keep]

    # Remove rows with missing values
    df = df.dropna()

    # Remove duplicate URLs
    df = df.drop_duplicates(subset=["URL"])

    # Save processed dataset
    Path("data/processed").mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(OUTPUT_FILE, index=False)

    print("\nProcessed dataset:")
    print(df.shape)

    print("\nLabel distribution:")
    print(df["label"].value_counts())

    print("\nSaved to:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    main()