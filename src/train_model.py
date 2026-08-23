import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
)


DATASET_PATH = "data/processed/phiusiil_ml.csv"


FEATURES = [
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
    print("PHISHING DETECTION - RANDOM FOREST")
    print("=" * 70)

    # ---------------------------------------------------------
    # 1. Load dataset
    # ---------------------------------------------------------

    print("\nLoading dataset...")

    df = pd.read_csv(DATASET_PATH)

    print(f"Dataset shape: {df.shape}")

    # ---------------------------------------------------------
    # 2. Separate features and target
    # ---------------------------------------------------------

    X = df[FEATURES]
    y = df["label"]

    print(f"\nFeatures: {X.shape}")
    print(f"Target:   {y.shape}")

    print("\nLabel distribution:")
    print(y.value_counts())

    # ---------------------------------------------------------
    # 3. Train/test split
    # ---------------------------------------------------------

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    print("\nTrain/Test split:")
    print(f"Training samples: {len(X_train)}")
    print(f"Testing samples:  {len(X_test)}")

    # ---------------------------------------------------------
    # 4. Create Random Forest
    # ---------------------------------------------------------

    print("\nTraining Random Forest...")

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        n_jobs=-1,
        class_weight="balanced",
    )

    model.fit(X_train, y_train)

    print("Training complete.")

    # ---------------------------------------------------------
    # 5. Make predictions
    # ---------------------------------------------------------

    print("\nGenerating predictions...")

    y_pred = model.predict(X_test)

    # ---------------------------------------------------------
    # 6. Evaluate
    # ---------------------------------------------------------

    accuracy = accuracy_score(y_test, y_pred)

    precision = precision_score(
        y_test,
        y_pred,
        pos_label=1,
    )

    recall = recall_score(
        y_test,
        y_pred,
        pos_label=1,
    )

    f1 = f1_score(
        y_test,
        y_pred,
        pos_label=1,
    )

    print("\n" + "=" * 70)
    print("MODEL PERFORMANCE")
    print("=" * 70)

    print(f"\nAccuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1 Score:  {f1:.4f}")

    # ---------------------------------------------------------
    # 7. Classification report
    # ---------------------------------------------------------

    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            y_pred,
            target_names=[
                "Legitimate",
                "Phishing",
            ],
        )
    )

    # ---------------------------------------------------------
    # 8. Confusion matrix
    # ---------------------------------------------------------

    print("Confusion Matrix:")

    cm = confusion_matrix(y_test, y_pred)

    print(cm)

    print("\nMatrix format:")
    print("[[TN FP]")
    print(" [FN TP]]")

    # ---------------------------------------------------------
    # 9. Feature importance
    # ---------------------------------------------------------

    feature_importance = pd.DataFrame({
        "feature": FEATURES,
        "importance": model.feature_importances_
    })

    feature_importance = feature_importance.sort_values(
        by="importance",
        ascending=False
    )

    print("\n" + "=" * 70)
    print("FEATURE IMPORTANCE")
    print("=" * 70)

    print(
        feature_importance.to_string(index=False)
    )

if __name__ == "__main__":
    main()