import sys
from pathlib import Path

import pandas as pd
from tqdm import tqdm

# Allow importing feature_extraction.py from src/
sys.path.append(str(Path(__file__).resolve().parent))

from feature_extraction import extract_features


INPUT_FILE = "data/processed/phiusiil_ml.csv"
OUTPUT_FILE = "data/processed/phiusiil_enhanced.csv"


# Original PhiUSIIL features
BASE_FEATURES = [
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
]


def main():

    print("=" * 70)
    print("BUILDING ENHANCED PHISHING DATASET")
    print("=" * 70)

    # ---------------------------------------------------------
    # 1. Load dataset
    # ---------------------------------------------------------

    print("\nLoading dataset...")

    df = pd.read_csv(INPUT_FILE)

    print(f"Original dataset: {df.shape}")

    # ---------------------------------------------------------
    # 2. Extract custom URL features
    # ---------------------------------------------------------

    print("\nExtracting custom URL features...")
    print("This may take a few minutes.")

    custom_features = []

    for url in tqdm(
        df["URL"],
        total=len(df),
        desc="Extracting features"
    ):
        custom_features.append(
            extract_features(url)
        )

    custom_df = pd.DataFrame(custom_features)

    print(
        f"\nCustom feature matrix: {custom_df.shape}"
    )

    # ---------------------------------------------------------
    # 3. Prefix custom features
    # ---------------------------------------------------------

    custom_df = custom_df.add_prefix("custom_")

    # ---------------------------------------------------------
    # 4. Select original PhiUSIIL features
    # ---------------------------------------------------------

    base_df = df[BASE_FEATURES].copy()

    # ---------------------------------------------------------
    # 5. Combine everything
    # ---------------------------------------------------------

    enhanced_df = pd.concat(
        [
            base_df.reset_index(drop=True),
            custom_df.reset_index(drop=True),
            df[["URL", "label"]].reset_index(drop=True),
        ],
        axis=1,
    )

    # ---------------------------------------------------------
    # 6. Check missing values
    # ---------------------------------------------------------

    print("\nChecking missing values...")

    missing = enhanced_df.isnull().sum().sum()

    print(f"Missing values: {missing}")

    # ---------------------------------------------------------
    # 7. Check columns
    # ---------------------------------------------------------

    print("\nChecking columns...")

    expected_columns = (
        BASE_FEATURES
        + list(custom_df.columns)
        + ["URL", "label"]
    )

    if list(enhanced_df.columns) != expected_columns:

        raise ValueError(
            "Enhanced dataset columns do not match expected columns."
        )

    print("Column check: OK")

    # ---------------------------------------------------------
    # 8. Save dataset
    # ---------------------------------------------------------

    Path(OUTPUT_FILE).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    enhanced_df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    # ---------------------------------------------------------
    # 9. Summary
    # ---------------------------------------------------------

    print("\n" + "=" * 70)
    print("ENHANCED DATASET CREATED")
    print("=" * 70)

    print(f"\nShape: {enhanced_df.shape}")

    print("\nColumns:")

    for column in enhanced_df.columns:
        print(f" - {column}")

    print("\nLabel distribution:")
    print(enhanced_df["label"].value_counts())

    print("\nSaved to:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    main()