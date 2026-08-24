from pathlib import Path

import joblib
import pandas as pd
from sklearn.inspection import permutation_importance


MODEL_PATH = Path("models/phishing_detector_model.joblib")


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


def calculate_permutation_importance(
    model,
    X_test,
    y_test,
    feature_names,
    top_n=10,
):
    """
    Calculate global permutation feature importance.

    This measures how much model performance changes when
    individual features are randomly shuffled.
    """

    result = permutation_importance(
        model,
        X_test,
        y_test,
        n_repeats=5,
        random_state=42,
        scoring="f1",
        n_jobs=-1,
    )

    importance = pd.DataFrame({
        "feature": feature_names,
        "importance_mean": result.importances_mean,
        "importance_std": result.importances_std,
    })

    importance = importance.sort_values(
        "importance_mean",
        ascending=False,
    )

    importance = importance.head(top_n)

    output = []

    for _, row in importance.iterrows():

        feature = row["feature"]

        output.append({
            "feature": feature,
            "name": FEATURE_LABELS.get(
                feature,
                feature.replace(
                    "custom_",
                    ""
                ).replace(
                    "_",
                    " "
                ).title()
            ),
            "importance": round(
                float(row["importance_mean"]),
                4
            ),
            "std": round(
                float(row["importance_std"]),
                4
            ),
        })

    return output


if __name__ == "__main__":
    print("Interpretability module loaded successfully.")