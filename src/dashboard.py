import requests
import streamlit as st


# =========================================================
# CONFIGURATION
# =========================================================

API_URL = "http://127.0.0.1:8001/predict"


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Phishing URL Detector",
    page_icon="🛡️",
    layout="centered",
)


# =========================================================
# HEADER
# =========================================================

st.title("🛡️ Phishing URL Detector")

st.write(
    "Enter a URL below to analyze its phishing risk "
    "using a machine learning model."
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
# PREDICTION
# =========================================================

if analyze:

    if not url.strip():

        st.warning("Please enter a URL.")

    else:

        try:

            with st.spinner("Analyzing URL..."):

                response = requests.post(
                    API_URL,
                    json={"url": url.strip()},
                    timeout=10,
                )

            if response.status_code != 200:

                st.error(
                    f"API error: {response.status_code}"
                )

            else:

                result = response.json()

                prediction = result["prediction"]
                risk_score = result["risk_score"]
                risk_level = result["risk_level"]

                phishing_probability = (
                    result["phishing_probability"]
                )

                legitimate_probability = (
                    result["legitimate_probability"]
                )

                st.divider()

                # -------------------------------------------------
                # RESULT
                # -------------------------------------------------

                st.subheader("Analysis Result")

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

                # -------------------------------------------------
                # RISK
                # -------------------------------------------------

                st.subheader("Risk Assessment")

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

                # -------------------------------------------------
                # PROBABILITIES
                # -------------------------------------------------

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

                # -------------------------------------------------
                # INTERPRETATION
                # -------------------------------------------------

                st.divider()

                st.subheader(
                    "Interpretation"
                )

                if prediction == "PHISHING":

                    st.warning(
                        "The model identified this URL as "
                        "potentially malicious. Avoid entering "
                        "personal information or credentials "
                        "until the URL has been independently verified."
                    )

                else:

                    st.info(
                        "The model classified this URL as "
                        "legitimate based on its URL characteristics. "
                        "This does not guarantee that the website is safe."
                    )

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
    "Phishing URL Detector • Machine Learning + FastAPI + Streamlit"
)