import requests
import streamlit as st
import pandas as pd
from pathlib import Path


# =========================================================
# CONFIGURATION
# =========================================================

API_URL = "http://127.0.0.1:8001/predict"

IMPORTANCE_PATH = Path(
    "models/permutation_importance.csv"
)


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Phishing URL Detector",
    page_icon="🛡️",
    layout="centered",
)


# =========================================================
# LOAD MODEL IMPORTANCE
# =========================================================

@st.cache_data
def load_feature_importance():

    if not IMPORTANCE_PATH.exists():
        return None

    try:

        df = pd.read_csv(
            IMPORTANCE_PATH
        )

        return df

    except Exception:
        return None


importance_df = load_feature_importance()


# =========================================================
# HEADER
# =========================================================

st.title("🛡️ Phishing URL Detector")

st.write(
    "Analyze a URL using a machine learning model trained "
    "on URL-based security characteristics."
)

st.caption(
    "Machine Learning • FastAPI • Streamlit • Explainable AI"
)

st.divider()


# =========================================================
# URL INPUT
# =========================================================

url = st.text_input(
    "Enter URL",
    placeholder="https://example.com",
)

analyze = st.button(
    "🔍 Analyze URL",
    use_container_width=True,
)


# =========================================================
# ANALYSIS
# =========================================================

if analyze:

    if not url.strip():

        st.warning(
            "Please enter a URL."
        )

    else:

        try:

            with st.spinner(
                "Analyzing URL..."
            ):

                response = requests.post(
                    API_URL,
                    json={
                        "url": url.strip()
                    },
                    timeout=10,
                )

            if response.status_code != 200:

                st.error(
                    f"API error: {response.status_code}"
                )

            else:

                result = response.json()

                prediction = result[
                    "prediction"
                ]

                risk_score = result[
                    "risk_score"
                ]

                risk_level = result[
                    "risk_level"
                ]

                phishing_probability = result[
                    "phishing_probability"
                ]

                legitimate_probability = result[
                    "legitimate_probability"
                ]

                st.divider()


                # =================================================
                # ANALYSIS RESULT
                # =================================================

                st.subheader(
                    "Analysis Result"
                )

                st.code(
                    result["url"],
                    language=None,
                )

                if prediction == "PHISHING":

                    st.error(
                        "🚨 PHISHING URL DETECTED"
                    )

                else:

                    st.success(
                        "✅ URL CLASSIFIED AS LEGITIMATE"
                    )


                # =================================================
                # RISK ASSESSMENT
                # =================================================

                st.subheader(
                    "Risk Assessment"
                )

                col1, col2 = st.columns(2)

                with col1:

                    st.metric(
                        "Risk Score",
                        f"{risk_score:.2f}/100",
                    )

                with col2:

                    st.metric(
                        "Risk Level",
                        risk_level,
                    )

                st.progress(
                    min(
                        max(
                            risk_score / 100,
                            0.0,
                        ),
                        1.0,
                    )
                )


                # =================================================
                # MODEL CONFIDENCE
                # =================================================

                st.subheader(
                    "Model Confidence"
                )

                col1, col2 = st.columns(2)

                with col1:

                    st.metric(
                        "Phishing Probability",
                        f"{phishing_probability * 100:.2f}%",
                    )

                with col2:

                    st.metric(
                        "Legitimate Probability",
                        f"{legitimate_probability * 100:.2f}%",
                    )


                # =================================================
                # URL-SPECIFIC EXPLANATION
                # =================================================

                st.divider()

                st.subheader(
                    "🔎 URL Characteristics"
                )

                features = result.get(
                    "features",
                    {}
                )

                reasons = []


                # -------------------------------------------------
                # IP ADDRESS
                # -------------------------------------------------

                if features.get(
                    "custom_has_ip_address",
                    0
                ) == 1:

                    reasons.append(
                        "🚨 The URL uses an IP address "
                        "instead of a normal domain name."
                    )


                # -------------------------------------------------
                # HTTPS
                # -------------------------------------------------

                if features.get(
                    "custom_has_https",
                    1
                ) == 0:

                    reasons.append(
                        "⚠️ The URL does not use HTTPS."
                    )


                # -------------------------------------------------
                # LOGIN
                # -------------------------------------------------

                if features.get(
                    "custom_has_login_keyword",
                    0
                ) == 1:

                    reasons.append(
                        "🚨 The URL contains a "
                        "login-related keyword."
                    )


                # -------------------------------------------------
                # VERIFY
                # -------------------------------------------------

                if features.get(
                    "custom_has_verify_keyword",
                    0
                ) == 1:

                    reasons.append(
                        "⚠️ The URL contains a "
                        "verification-related keyword."
                    )


                # -------------------------------------------------
                # ACCOUNT
                # -------------------------------------------------

                if features.get(
                    "custom_has_account_keyword",
                    0
                ) == 1:

                    reasons.append(
                        "⚠️ The URL contains an "
                        "account-related keyword."
                    )


                # -------------------------------------------------
                # PAYMENT
                # -------------------------------------------------

                if features.get(
                    "custom_has_payment_keyword",
                    0
                ) == 1:

                    reasons.append(
                        "🚨 The URL contains a "
                        "payment-related keyword."
                    )


                # -------------------------------------------------
                # PASSWORD
                # -------------------------------------------------

                if features.get(
                    "custom_has_password_keyword",
                    0
                ) == 1:

                    reasons.append(
                        "🚨 The URL contains a "
                        "password-related keyword."
                    )


                # -------------------------------------------------
                # OBFUSCATION
                # -------------------------------------------------

                if features.get(
                    "custom_has_obfuscation",
                    0
                ) == 1:

                    reasons.append(
                        "🚨 The URL contains "
                        "obfuscated characters."
                    )


                # -------------------------------------------------
                # DIGITS
                # -------------------------------------------------

                digit_count = features.get(
                    "custom_num_digits",
                    0
                )

                if digit_count >= 5:

                    reasons.append(
                        f"⚠️ The URL contains a "
                        f"relatively high number of digits "
                        f"({digit_count})."
                    )


                # -------------------------------------------------
                # SUBDOMAINS
                # -------------------------------------------------

                subdomain_count = features.get(
                    "custom_num_subdomains",
                    0
                )

                if subdomain_count >= 3:

                    reasons.append(
                        f"⚠️ The URL contains "
                        f"multiple subdomains "
                        f"({subdomain_count})."
                    )


                # -------------------------------------------------
                # SPECIAL CHARACTERS
                # -------------------------------------------------

                special_count = features.get(
                    "custom_num_special_chars",
                    0
                )

                if special_count >= 10:

                    reasons.append(
                        "⚠️ The URL contains a "
                        "relatively high number of "
                        "special characters."
                    )


                # -------------------------------------------------
                # DISPLAY
                # -------------------------------------------------

                if reasons:

                    for reason in reasons:

                        st.write(
                            reason
                        )

                else:

                    st.success(
                        "✓ No major suspicious URL "
                        "characteristics were detected."
                    )


                # =================================================
                # MODEL INTERPRETABILITY
                # =================================================

                st.divider()

                st.subheader(
                    "🧠 Model Interpretability"
                )

                st.write(
                    "These are the URL features that had "
                    "the greatest influence on model "
                    "performance during permutation "
                    "importance analysis."
                )

                if importance_df is not None:

                    display_df = (
                        importance_df
                        .head(10)
                        .copy()
                    )

                    display_df = display_df[
                        [
                            "name",
                            "importance",
                        ]
                    ]

                    display_df.columns = [
                        "Feature",
                        "Importance",
                    ]

                    st.dataframe(
                        display_df,
                        use_container_width=True,
                        hide_index=True,
                    )

                    st.bar_chart(
                        display_df.set_index(
                            "Feature"
                        )["Importance"]
                    )

                else:

                    st.info(
                        "Model interpretability data "
                        "is not available yet."
                    )


                # =================================================
                # INTERPRETATION
                # =================================================

                st.divider()

                st.subheader(
                    "📋 Interpretation"
                )

                if prediction == "PHISHING":

                    st.warning(
                        "The model identified this URL as "
                        "potentially malicious based on its "
                        "URL characteristics. Avoid entering "
                        "personal information or credentials "
                        "until the URL has been independently "
                        "verified."
                    )

                else:

                    st.info(
                        "The model classified this URL as "
                        "legitimate based on its URL "
                        "characteristics. This does not "
                        "guarantee that the website is safe."
                    )


                # =================================================
                # TECHNICAL DETAILS
                # =================================================

                with st.expander(
                    "⚙️ Technical Details"
                ):

                    st.write(
                        "**Model:** "
                        "HistGradientBoosting"
                    )

                    st.write(
                        "**Feature count:** "
                        "22 URL-based features"
                    )

                    st.write(
                        "**Dataset:** "
                        "PhiUSIIL"
                    )

                    st.write(
                        "**Task:** "
                        "Binary phishing URL classification"
                    )

                    st.write(
                        "**Risk score:** "
                        "Phishing probability × 100"
                    )


        # =========================================================
        # ERROR HANDLING
        # =========================================================

        except requests.exceptions.ConnectionError:

            st.error(
                "Could not connect to the FastAPI backend."
            )

            st.info(
                "Make sure FastAPI is running with:\n\n"
                "`python -m uvicorn src.api:app --reload`"
            )

        except requests.exceptions.Timeout:

            st.error(
                "The API request timed out."
            )

        except Exception as error:

            st.error(
                f"Unexpected error: {error}"
            )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "Phishing URL Detector • "
    "Machine Learning + FastAPI + Streamlit"
)