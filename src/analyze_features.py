import pandas as pd


DATASET_PATH = "data/processed/phiusiil_ml.csv"


def main():

    df = pd.read_csv(DATASET_PATH)

    print("=" * 70)
    print("FEATURE ANALYSIS")
    print("=" * 70)

    # ---------------------------------------------------------
    # HTTPS vs label
    # ---------------------------------------------------------

    print("\nHTTPS vs Label")
    print("-" * 70)

    https_table = pd.crosstab(
        df["IsHTTPS"],
        df["label"],
        margins=True
    )

    print(https_table)

    print("\nHTTPS percentages within each HTTPS group:")

    https_percentage = pd.crosstab(
        df["IsHTTPS"],
        df["label"],
        normalize="index"
    ) * 100

    print(https_percentage.round(2))

    # ---------------------------------------------------------
    # Other important features
    # ---------------------------------------------------------

    important_features = [
        "NoOfOtherSpecialCharsInURL",
        "NoOfDegitsInURL",
        "LetterRatioInURL",
        "DegitRatioInURL",
        "SpacialCharRatioInURL",
        "URLLength",
        "NoOfSubDomain",
        "NoOfLettersInURL",
        "DomainLength",
    ]

    print("\nFeature statistics by label")
    print("-" * 70)

    for feature in important_features:

        print(f"\n{feature}")

        print(
            df.groupby("label")[feature]
            .agg(["mean", "median", "min", "max"])
            .round(3)
        )


if __name__ == "__main__":
    main()