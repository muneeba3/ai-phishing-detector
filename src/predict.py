
import sys
from pathlib import Path

import joblib
import pandas as pd

# Make imports work when running:
# python src\predict.py "https://example.com"
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.feature_extraction import extract_features


MODEL_PATH = PROJECT_ROOT / "models" / "phishing_detector_model.joblib"
FEATURES_PATH = PROJECT_ROOT / "models" / "phishing_detector_features.joblib"


# =========================================================
# MODEL FEATURES
# =========================================================

def build_model_features(url, feature_names):
    """
    Extract URL features and return them in the exact
    order expected by the trained model.
    """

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


# =========================================================
# EXPLANATION
# =========================================================

def explain_prediction(features):
    """
    Generate a human-readable explanation based on the
    actual URL characteristics extracted from the URL.

    This is a rule-based explanation layer. It does not
    claim that each feature caused the model prediction.
    """

    reasons = []

    # -----------------------------------------------------
    # IP ADDRESS
    # -----------------------------------------------------

    if features.get("custom_has_ip_address", 0) == 1:

        reasons.append(
            "The URL uses an IP address instead of a "
            "normal domain name."
        )

    # -----------------------------------------------------
    # HTTPS
    # -----------------------------------------------------

    if features.get("custom_has_https", 1) == 0:

        reasons.append(
            "The URL does not use HTTPS."
        )

    # -----------------------------------------------------
    # LOGIN
    # -----------------------------------------------------

    if features.get("custom_has_login_keyword", 0) == 1:

        reasons.append(
            "The URL contains a login-related keyword."
        )

    # -----------------------------------------------------
    # VERIFY
    # -----------------------------------------------------

    if features.get("custom_has_verify_keyword", 0) == 1:

        reasons.append(
            "The URL contains a verification-related keyword."
        )

    # -----------------------------------------------------
    # ACCOUNT
    # -----------------------------------------------------

    if features.get("custom_has_account_keyword", 0) == 1:

        reasons.append(
            "The URL contains an account-related keyword."
        )

    # -----------------------------------------------------
    # PAYMENT
    # -----------------------------------------------------

    if features.get("custom_has_payment_keyword", 0) == 1:

        reasons.append(
            "The URL contains a payment-related keyword."
        )

    # -----------------------------------------------------
    # PASSWORD
    # -----------------------------------------------------

    if features.get("custom_has_password_keyword", 0) == 1:

        reasons.append(
            "The URL contains a password-related keyword."
        )

    # -----------------------------------------------------
    # OBFUSCATION
    # -----------------------------------------------------

    if features.get("custom_has_obfuscation", 0) == 1:

        reasons.append(
            "The URL contains potentially obfuscated "
            "characters."
        )

    # -----------------------------------------------------
    # URL LENGTH
    # -----------------------------------------------------

    url_length = features.get(
        "custom_url_length",
        0
    )

    if url_length >= 100:

        reasons.append(
            f"The URL is unusually long "
            f"({url_length} characters)."
        )

    # -----------------------------------------------------
    # HOSTNAME LENGTH
    # -----------------------------------------------------

    hostname_length = features.get(
        "custom_hostname_length",
        0
    )

    if hostname_length >= 50:

        reasons.append(
            f"The hostname is unusually long "
            f"({hostname_length} characters)."
        )

    # -----------------------------------------------------
    # DIGITS
    # -----------------------------------------------------

    digit_count = features.get(
        "custom_num_digits",
        0
    )

    if digit_count >= 5:

        reasons.append(
            f"The URL contains a relatively high number "
            f"of digits ({digit_count})."
        )

    # -----------------------------------------------------
    # SUBDOMAINS
    # -----------------------------------------------------

    subdomain_count = features.get(
        "custom_num_subdomains",
        0
    )

    if subdomain_count >= 3:

        reasons.append(
            f"The URL contains multiple subdomains "
            f"({subdomain_count})."
        )

    # -----------------------------------------------------
    # SPECIAL CHARACTERS
    # -----------------------------------------------------

    special_count = features.get(
        "custom_num_special_chars",
        0
    )

    if special_count >= 10:

        reasons.append(
            "The URL contains a relatively high number "
            "of special characters."
        )

    # -----------------------------------------------------
    # FALLBACK
    # -----------------------------------------------------

    if not reasons:

        reasons.append(
            "No major suspicious URL characteristics "
            "were detected."
        )

    return reasons


# =========================================================
# PREDICTION
# =========================================================

def predict_url(url):

    if not MODEL_PATH.exists():

        raise FileNotFoundError(
            f"Model not found: {MODEL_PATH}"
        )

    if not FEATURES_PATH.exists():

        raise FileNotFoundError(
            f"Feature list not found: {FEATURES_PATH}"
        )

    model = joblib.load(
        MODEL_PATH
    )

    feature_names = joblib.load(
        FEATURES_PATH
    )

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

    # -----------------------------------------------------
    # RISK SCORE
    # -----------------------------------------------------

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

    # -----------------------------------------------------
    # EXPLANATION
    # -----------------------------------------------------

    explanation = explain_prediction(
        features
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
        "explanation": explanation,
    }


# =========================================================
# CLI DISPLAY
# =========================================================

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
    # EXPLANATION
    # -----------------------------------------------------

    print(
        "\nWhy was this URL classified this way?"
    )

    for reason in result["explanation"]:

        print(
            f" - {reason}"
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


# =========================================================
# MAIN
# =========================================================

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

        print(
            "ERROR: URL cannot be empty."
        )

        return

    try:

        result = predict_url(
            url
        )

        display_result(
            result
        )

    except Exception as error:

        print("\nERROR:")
        print(error)

        sys.exit(1)


if __name__ == "__main__":
    main()
