import sys
from pathlib import Path

import joblib
import pandas as pd

sys.path.append(str(Path(__file__).resolve().parent))

from feature_extraction import extract_features


MODEL_PATH = Path("models/phishing_detector_model.joblib")
FEATURES_PATH = Path("models/phishing_detector_features.joblib")


# Human-readable names for model features
FEATURE_LABELS = {
    "custom_url_length": "URL length",
    "custom_hostname_length": "Hostname length",
    "custom_path_length": "Path length",
    "custom_num_dots": "Number of dots",
    "custom_num_hyphens": "Number of hyphens",
    "custom_num_underscores": "Number of underscores",
    "custom_num_digits": "Number of digits",
    "custom_num_special_chars": "Number of special characters",
    "custom_has_https": "HTTPS usage",
    "custom_has_at_symbol": "@ symbol",
    "custom_has_ip_address": "IP address usage",
    "custom_num_subdomains": "Number of subdomains",
    "custom_has_query": "Query string",
    "custom_query_length": "Query length",
    "custom_has_obfuscation": "Obfuscation",
    "custom_num_obfuscated_chars": "Obfuscated characters",
    "custom_obfuscation_ratio": "Obfuscation ratio",
    "custom_has_login_keyword": "Login keyword",
    "custom_has_verify_keyword": "Verify keyword",
    "custom_has_account_keyword": "Account keyword",
    "custom_has_payment_keyword": "Payment keyword",
    "custom_has_password_keyword": "Password keyword",
    "custom_has_secure_keyword": "Secure keyword",
}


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


def explain_url_features(features):
    """
    Rule-based explanation of suspicious URL characteristics.

    These rules explain visible URL characteristics.
    They are NOT claims about the internal decision process
    of the machine-learning model.
    """

    reasons = []

    if features.get("custom_has_ip_address", 0) == 1:
        reasons.append(
            "The URL uses an IP address instead of a normal domain name."
        )

    if features.get("custom_has_at_symbol", 0) == 1:
        reasons.append(
            "The URL contains an @ symbol."
        )

    if features.get("custom_has_login_keyword", 0) == 1:
        reasons.append(
            "The URL contains a login-related keyword."
        )

    if features.get("custom_has_verify_keyword", 0) == 1:
        reasons.append(
            "The URL contains a verification-related keyword."
        )

    if features.get("custom_has_account_keyword", 0) == 1:
        reasons.append(
            "The URL contains an account-related keyword."
        )

    if features.get("custom_has_payment_keyword", 0) == 1:
        reasons.append(
            "The URL contains a payment-related keyword."
        )

    if features.get("custom_has_password_keyword", 0) == 1:
        reasons.append(
            "The URL contains a password-related keyword."
        )

    if features.get("custom_has_obfuscation", 0) == 1:
        reasons.append(
            "The URL contains potentially obfuscated characters."
        )

    if features.get("custom_num_digits", 0) >= 5:
        reasons.append(
            f"The URL contains a relatively high number "
            f"of digits ({features['custom_num_digits']})."
        )

    if features.get("custom_num_special_chars", 0) >= 8:
        reasons.append(
            "The URL contains a relatively high number "
            "of special characters."
        )

    if features.get("custom_num_subdomains", 0) >= 3:
        reasons.append(
            "The URL contains multiple subdomains."
        )

    if features.get("custom_url_length", 0) >= 100:
        reasons.append(
            "The URL is unusually long."
        )

    if features.get("custom_path_length", 0) >= 50:
        reasons.append(
            "The URL contains a relatively long path."
        )

    if not reasons:
        reasons.append(
            "No major suspicious URL characteristics were detected."
        )

    return reasons


def get_model_feature_importance(model, feature_names, top_n=5):
    """
    Return the globally important model features.

    Random Forest and HistGradientBoosting expose feature_importances_
    differently. The selected Day 2 model is HistGradientBoosting,
    so we use permutation-style/global importance only when available.

    If the model does not expose feature_importances_, return an empty list.
    """

    if not hasattr(model, "feature_importances_"):
        return []

    importance = pd.DataFrame({
        "feature": feature_names,
        "importance": model.feature_importances_,
    })

    importance = importance.sort_values(
        "importance",
        ascending=False,
    ).head(top_n)

    results = []

    for _, row in importance.iterrows():

        feature = row["feature"]

        results.append({
            "feature": feature,
            "name": FEATURE_LABELS.get(
                feature,
                feature.replace("custom_", "").replace("_", " ").title()
            ),
            "importance": float(row["importance"]),
        })

    return results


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

    explanations = explain_url_features(features)

    model_importance = get_model_feature_importance(
        model,
        feature_names,
        top_n=5
    )

    return {
        "url": url,
        "prediction": result,
        "label": int(prediction),
        "phishing_probability": phishing_probability,
        "legitimate_probability": legitimate_probability,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "features": features,
        "explanations": explanations,
        "model_feature_importance": model_importance,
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

    # -----------------------------------------------------
    # Rule-based explanation
    # -----------------------------------------------------

    print("\nWhy was this URL classified this way?")

    for reason in result["explanations"]:
        print(f" - {reason}")

    # -----------------------------------------------------
    # Model interpretability
    # -----------------------------------------------------

    if result["model_feature_importance"]:

        print("\nTop model features:")

        for index, item in enumerate(
            result["model_feature_importance"],
            start=1
        ):
            print(
                f" {index}. "
                f"{item['name']} "
                f"({item['importance']:.4f})"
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
            'python src\\predict.py '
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