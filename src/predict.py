import sys
from pathlib import Path

import joblib
import pandas as pd

sys.path.append(str(Path(__file__).resolve().parent))

from src.feature_extraction import extract_features


MODEL_PATH = Path("models/phishing_detector_model.joblib")
FEATURES_PATH = Path("models/phishing_detector_features.joblib")


def build_model_features(url, feature_names):

    custom = extract_features(url)

    custom_prefixed = {
        f"custom_{key}": value
        for key, value in custom.items()
    }

    missing = [
        feature
        for feature in feature_names
        if feature not in custom_prefixed
    ]

    if missing:
        raise ValueError(
            "Missing model features:\n"
            + "\n".join(missing)
        )

    return {
        feature: custom_prefixed[feature]
        for feature in feature_names
    }


def predict_url(url):

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model not found: {MODEL_PATH}"
        )

    if not FEATURES_PATH.exists():
        raise FileNotFoundError(
            f"Feature list not found: {FEATURES_PATH}"
        )

    model = joblib.load(MODEL_PATH)

    feature_names = joblib.load(FEATURES_PATH)

    features = build_model_features(
        url,
        feature_names
    )

    X = pd.DataFrame(
        [features],
        columns=feature_names
    )

    prediction = model.predict(X)[0]

    probabilities = model.predict_proba(X)[0]

    class_probabilities = dict(
        zip(
            model.classes_,
            probabilities
        )
    )

    phishing_probability = class_probabilities.get(
        1,
        0.0
    )

    legitimate_probability = class_probabilities.get(
        0,
        0.0
    )

    if prediction == 1:
        result = "PHISHING"
    else:
        result = "LEGITIMATE"

    # Convert phishing probability into a
    # simple 0–100 risk score.
    risk_score = round(
        phishing_probability * 100,
        2
    )

    if risk_score >= 80:
        risk_level = "HIGH"
    elif risk_score >= 50:
        risk_level = "MEDIUM"
    elif risk_score >= 20:
        risk_level = "LOW"
    else:
        risk_level = "MINIMAL"

    return {
        "url": url,
        "prediction": result,
        "label": int(prediction),
        "phishing_probability": phishing_probability,
        "legitimate_probability": legitimate_probability,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "features": features,
    }


def display_result(result):

    print()
    print("=" * 60)
    print("PHISHING URL DETECTOR")
    print("=" * 60)

    print("\nURL:")
    print(result["url"])

    print("\nPrediction:")
    print(result["prediction"])

    print(
        f"\nPhishing probability: "
        f"{result['phishing_probability'] * 100:.2f}%"
    )

    print(
        f"Legitimate probability: "
        f"{result['legitimate_probability'] * 100:.2f}%"
    )

    print(
        f"\nRisk score: "
        f"{result['risk_score']}/100"
    )

    print(
        f"Risk level: "
        f"{result['risk_level']}"
    )

    print("\n" + "-" * 60)

    if result["prediction"] == "PHISHING":
        print(
            "WARNING: This URL was classified as PHISHING."
        )
    else:
        print(
            "This URL was classified as LEGITIMATE."
        )

    print("=" * 60)


def main():

    if len(sys.argv) < 2:

        print("=" * 60)
        print("PHISHING URL DETECTOR")
        print("=" * 60)

        print("\nUsage:")
        print(
            'python src/predict.py '
            '"https://example.com"'
        )

        return

    url = " ".join(
        sys.argv[1:]
    ).strip()

    if not url:
        print("ERROR: URL cannot be empty.")
        return

    try:

        result = predict_url(url)

        display_result(result)

    except Exception as error:

        print("\nERROR:")
        print(error)

        sys.exit(1)


if __name__ == "__main__":
    main()