from pathlib import Path

import joblib
import pandas as pd

from sklearn.ensemble import (
    RandomForestClassifier,
    HistGradientBoostingClassifier,
)
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
)
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline


DATASET_PATH = "data/processed/phiusiil_enhanced.csv"

MODEL_PATH = "models/phishing_detector_model.joblib"
FEATURES_PATH = "models/phishing_detector_features.joblib"
RESULTS_PATH = "models/model_comparison.csv"


# =========================================================
# FEATURES
# =========================================================

CUSTOM_FEATURES = [
    "custom_url_length",
    "custom_hostname_length",
    "custom_path_length",
    "custom_num_dots",
    "custom_num_hyphens",
    "custom_num_underscores",
    "custom_num_digits",
    "custom_num_special_chars",
    "custom_has_at_symbol",
    "custom_has_ip_address",
    "custom_num_subdomains",
    "custom_has_query",
    "custom_query_length",
    "custom_has_obfuscation",
    "custom_num_obfuscated_chars",
    "custom_obfuscation_ratio",
    "custom_has_login_keyword",
    "custom_has_verify_keyword",
    "custom_has_account_keyword",
    "custom_has_payment_keyword",
    "custom_has_password_keyword",
    "custom_has_secure_keyword",
]


# =========================================================
# MODELS
# =========================================================

def build_models():

    models = {

        "Logistic Regression": Pipeline([
            (
                "scaler",
                StandardScaler()
            ),
            (
                "classifier",
                LogisticRegression(
                    max_iter=1000,
                    class_weight="balanced",
                    random_state=42,
                )
            ),
        ]),

        "Random Forest": RandomForestClassifier(
            n_estimators=300,
            random_state=42,
            n_jobs=-1,
            class_weight="balanced",
        ),

        "HistGradientBoosting": HistGradientBoostingClassifier(
            max_iter=200,
            learning_rate=0.08,
            max_leaf_nodes=31,
            random_state=42,
        ),
    }

    return models


# =========================================================
# EVALUATION
# =========================================================

def evaluate_model(
    name,
    model,
    X_train,
    X_test,
    y_train,
    y_test,
):

    print("\n" + "=" * 70)
    print(f"TRAINING: {name}")
    print("=" * 70)

    model.fit(
        X_train,
        y_train,
    )

    print("Training complete.")

    y_pred = model.predict(
        X_test
    )

    accuracy = accuracy_score(
        y_test,
        y_pred,
    )

    precision = precision_score(
        y_test,
        y_pred,
        zero_division=0,
    )

    recall = recall_score(
        y_test,
        y_pred,
        zero_division=0,
    )

    f1 = f1_score(
        y_test,
        y_pred,
        zero_division=0,
    )

    cm = confusion_matrix(
        y_test,
        y_pred,
    )

    print("\nPerformance:")
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1 Score:  {f1:.4f}")

    print("\nClassification Report:")

    print(
        classification_report(
            y_test,
            y_pred,
            target_names=[
                "Legitimate",
                "Phishing",
            ],
            zero_division=0,
        )
    )

    print("Confusion Matrix:")
    print(cm)

    return {
        "name": name,
        "model": model,
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "confusion_matrix": cm,
    }


# =========================================================
# MAIN
# =========================================================

def main():

    print("=" * 70)
    print("PHISHING DETECTION — DAY 2 MODEL COMPARISON")
    print("=" * 70)

    # -----------------------------------------------------
    # Load dataset
    # -----------------------------------------------------

    print("\nLoading dataset...")

    df = pd.read_csv(
        DATASET_PATH
    )

    print(
        f"Dataset shape: {df.shape}"
    )

    # -----------------------------------------------------
    # Verify target
    # -----------------------------------------------------

    print("\n" + "=" * 70)
    print("TARGET LABEL VERIFICATION")
    print("=" * 70)

    print(
        "\nLabel distribution:"
    )

    print(
        df["label"].value_counts()
    )

    print(
        "\nLabel meaning:"
    )

    print("0 = Legitimate")
    print("1 = Phishing")

    # -----------------------------------------------------
    # Features / target
    # -----------------------------------------------------

    X = df[
        CUSTOM_FEATURES
    ]

    y = df[
        "label"
    ]

    print(
        f"\nNumber of features: {len(CUSTOM_FEATURES)}"
    )

    print(
        f"Number of samples:  {len(df)}"
    )

    # -----------------------------------------------------
    # Verify missing values
    # -----------------------------------------------------

    missing = X.isna().sum().sum()

    print(
        f"\nMissing feature values: {missing}"
    )

    if missing > 0:

        raise ValueError(
            "Dataset contains missing feature values."
        )

    # -----------------------------------------------------
    # Train/test split
    # -----------------------------------------------------

    print("\n" + "=" * 70)
    print("TRAIN / TEST SPLIT")
    print("=" * 70)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    print(
        f"\nTraining samples: {len(X_train)}"
    )

    print(
        f"Testing samples:  {len(X_test)}"
    )

    print(
        "\nTraining label distribution:"
    )

    print(
        y_train.value_counts()
    )

    print(
        "\nTesting label distribution:"
    )

    print(
        y_test.value_counts()
    )

    # -----------------------------------------------------
    # Train models
    # -----------------------------------------------------

    models = build_models()

    results = []

    for name, model in models.items():

        result = evaluate_model(
            name,
            model,
            X_train,
            X_test,
            y_train,
            y_test,
        )

        results.append(
            result
        )

    # -----------------------------------------------------
    # Compare models
    # -----------------------------------------------------

    print("\n" + "=" * 70)
    print("MODEL COMPARISON")
    print("=" * 70)

    comparison = pd.DataFrame([
        {
            "Model": result["name"],
            "Accuracy": result["accuracy"],
            "Precision": result["precision"],
            "Recall": result["recall"],
            "F1": result["f1"],
        }
        for result in results
    ])

    comparison = comparison.sort_values(
        "F1",
        ascending=False,
    )

    print(
        comparison.to_string(
            index=False,
            float_format=lambda value: f"{value:.4f}",
        )
    )

    # -----------------------------------------------------
    # Select best model
    # -----------------------------------------------------

    best_result = max(
        results,
        key=lambda result: result["f1"],
    )

    best_model = best_result["model"]

    print("\n" + "=" * 70)
    print("BEST MODEL")
    print("=" * 70)

    print(
        f"\nSelected model: {best_result['name']}"
    )

    print(
        f"Accuracy:  {best_result['accuracy']:.4f}"
    )

    print(
        f"Precision: {best_result['precision']:.4f}"
    )

    print(
        f"Recall:    {best_result['recall']:.4f}"
    )

    print(
        f"F1 Score:  {best_result['f1']:.4f}"
    )

    print("\nConfusion Matrix:")

    print(
        best_result["confusion_matrix"]
    )

    # -----------------------------------------------------
    # Save comparison
    # -----------------------------------------------------

    Path("models").mkdir(
        parents=True,
        exist_ok=True,
    )

    comparison.to_csv(
        RESULTS_PATH,
        index=False,
    )

    # -----------------------------------------------------
    # Save best model
    # -----------------------------------------------------

    joblib.dump(
        best_model,
        MODEL_PATH,
    )

    joblib.dump(
        CUSTOM_FEATURES,
        FEATURES_PATH,
    )

    print("\n" + "=" * 70)
    print("SAVED FILES")
    print("=" * 70)

    print(
        f"\nBest model:\n{MODEL_PATH}"
    )

    print(
        f"\nFeature list:\n{FEATURES_PATH}"
    )

    print(
        f"\nModel comparison:\n{RESULTS_PATH}"
    )

    print("\n" + "=" * 70)
    print("DAY 2 ML TRAINING COMPLETE")
    print("=" * 70)


if __name__ == "__main__":
    main()