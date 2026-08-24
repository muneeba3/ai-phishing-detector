from pathlib import Path

import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent)
)

from interpretability import calculate_permutation_importance


DATASET_PATH = Path(
    "data/processed/phiusiil_enhanced.csv"
)

MODEL_PATH = Path(
    "models/phishing_detector_model.joblib"
)

FEATURES_PATH = Path(
    "models/phishing_detector_features.joblib"
)

OUTPUT_PATH = Path(
    "models/permutation_importance.csv"
)


def main():

    print("=" * 70)
    print("MODEL INTERPRETABILITY")
    print("=" * 70)

    print("\nLoading dataset...")

    df = pd.read_csv(DATASET_PATH)

    feature_names = joblib.load(
        FEATURES_PATH
    )

    model = joblib.load(
        MODEL_PATH
    )

    X = df[feature_names]

    y = df["label"]

    print(
        f"Dataset: {len(df):,} samples"
    )

    print(
        f"Features: {len(feature_names)}"
    )

    print("\nCreating evaluation split...")

    _, X_test, _, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    print(
        f"Evaluation samples: {len(X_test):,}"
    )

    print("\nCalculating permutation importance...")

    importance = calculate_permutation_importance(
        model,
        X_test,
        y_test,
        feature_names,
        top_n=len(feature_names),
    )

    result = pd.DataFrame(importance)

    Path("models").mkdir(
        parents=True,
        exist_ok=True
    )

    result.to_csv(
        OUTPUT_PATH,
        index=False
    )

    print("\n" + "=" * 70)
    print("TOP MODEL FEATURES")
    print("=" * 70)

    print(
        result.head(10).to_string(
            index=False
        )
    )

    print("\nSaved to:")
    print(OUTPUT_PATH)

    print("\n" + "=" * 70)
    print("INTERPRETABILITY COMPLETE")
    print("=" * 70)


if __name__ == "__main__":
    main()