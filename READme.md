# 🛡️ Phishing URL Detector

A machine-learning application for detecting potentially phishing URLs using URL-based security characteristics.

The project combines:

* Machine Learning
* Python
* FastAPI
* Streamlit
* Explainable AI
* Permutation Importance

---

## Project Overview

The Phishing URL Detector analyses a submitted URL and predicts whether it is:

* **LEGITIMATE**
* **PHISHING**

The system also provides:

* Phishing probability
* Legitimate probability
* Risk score
* Risk level
* URL characteristic explanations
* Model feature importance

> **Important:** A URL classified as legitimate is not guaranteed to be safe. This project is a machine-learning prototype for URL-based phishing detection.

---

## System Architecture

```text
User
 │
 ▼
Streamlit Dashboard
 │
 ▼
FastAPI REST API
 │
 ▼
URL Feature Extraction
 │
 ▼
Machine Learning Model
 │
 ▼
Prediction + Probabilities
 │
 ▼
Risk Assessment + Explanation
```

---

## Features

### URL Analysis

The feature extraction pipeline analyses characteristics including:

* URL length
* Hostname length
* Path length
* Number of dots
* Number of hyphens
* Number of underscores
* Number of digits
* Number of special characters
* HTTPS usage
* IP-address usage
* Number of subdomains
* Query parameters
* Obfuscation
* Login-related keywords
* Verification-related keywords
* Account-related keywords
* Payment-related keywords
* Password-related keywords
* Secure-related keywords

### Risk Assessment

The phishing probability is converted into a 0–100 risk score.

| Risk Score | Risk Level |
| ---------: | ---------- |
|    0–19.99 | MINIMAL    |
|   20–49.99 | LOW        |
|   50–79.99 | MEDIUM     |
|     80–100 | HIGH       |

---

## Machine Learning

The project evaluated multiple classification models.

The selected model was **HistGradientBoosting**.

### Test Performance

| Metric    | Result |
| --------- | -----: |
| Accuracy  | 99.51% |
| Precision | 99.74% |
| Recall    | 99.11% |
| F1 Score  | 99.43% |

These results are based on the project's held-out test set.

They should not be interpreted as guaranteed real-world performance.

---

## Explainable AI

Permutation importance was used to identify the URL characteristics that had the greatest influence on model performance.

### Top Features

| Feature                      | Importance |
| ---------------------------- | ---------: |
| Hostname length              |     0.3346 |
| URL length                   |     0.3118 |
| Path length                  |     0.2191 |
| Number of digits             |     0.0637 |
| Number of subdomains         |     0.0397 |
| Login keyword                |     0.0015 |
| Number of dots               |     0.0007 |
| Number of hyphens            |     0.0004 |
| Number of special characters |     0.0004 |
| Verify keyword               |     0.0002 |

The results are available in:

```text
models/permutation_importance.csv
```

---

## Project Structure

```text
phishing-detector/
│
├── data/
│   └── processed/
│       └── phiusiil_enhanced.csv
│
├── models/
│   ├── phishing_detector_model.joblib
│   ├── phishing_detector_features.joblib
│   ├── model_comparison.csv
│   └── permutation_importance.csv
│
├── reports/
│   ├── day2_model_evaluation.md
│   ├── day4_evaluation.md
│   └── model_limitations.md
│
├── screenshots/
│   ├── legitimate-url.png
│   ├── phishing-url.png
│   └── model-interpretability.png
│
├── src/
│   ├── api.py
│   ├── predict.py
│   ├── feature_extraction.py
│   ├── interpretability.py
│   └── generate_interpretability.py
│
├── app.py
├── requirements.txt
└── README.md
```

---

## Running the Project

### 1. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Windows CMD:

```cmd
.venv\Scripts\activate
```

### 2. Install dependencies

```cmd
pip install -r requirements.txt
```

### 3. Start FastAPI

```cmd
python -m uvicorn src.api:app --reload --port 8001
```

The API will be available at:

```text
http://127.0.0.1:8001
```

### 4. Start Streamlit

Open a second terminal:

```cmd
streamlit run app.py
```

The dashboard will normally open at:

```text
http://localhost:8501
```

---

## API

### Health Check

```http
GET /health
```

Example response:

```json
{
  "status": "healthy"
}
```

### Prediction

```http
POST /predict
```

Request:

```json
{
  "url": "https://www.microsoft.com"
}
```

Example response:

```json
{
  "url": "https://www.microsoft.com",
  "prediction": "LEGITIMATE",
  "risk_score": 0.24,
  "risk_level": "MINIMAL",
  "phishing_probability": 0.0024,
  "legitimate_probability": 0.9976
}
```

---

## Example Predictions

### Legitimate URL

```text
https://www.microsoft.com
```

Result:

```text
Prediction: LEGITIMATE
Risk Score: 0.24/100
Risk Level: MINIMAL
Phishing Probability: 0.24%
```

### Phishing URL

```text
http://192.168.1.10/login
```

Result:

```text
Prediction: PHISHING
Risk Score: 100/100
Risk Level: HIGH
Phishing Probability: 100%
```

The model identified characteristics including:

* IP address instead of a normal domain
* Login-related keyword
* High number of digits

---

## Edge-Case Testing

The project includes automated edge-case testing.

Results:

```text
Tests completed successfully: 12
Tests failed:                 0
```

The test suite includes legitimate URLs, IP-based URLs, login URLs, verification URLs, account URLs, and other structurally suspicious URLs.

---

## Screenshots

### Legitimate URL

![Legitimate URL](screenshots/legitimate-url.png)

### Phishing URL

![Phishing URL](screenshots/phishing-url.png)

### Model Interpretability

![Model Interpretability](screenshots/model-interpretability.png)

---

## Limitations

The detector analyses URL characteristics rather than independently verifying the website.

It does not currently perform:

* Website-content analysis
* DNS reputation analysis
* Certificate reputation analysis
* External threat-intelligence lookup
* Redirect-chain analysis
* Website ownership verification

The model may also produce false positives for unfamiliar URLs whose characteristics resemble phishing URLs in the training data.

See:

```text
reports/model_limitations.md
```

for further discussion.

---

## Future Improvements

Potential improvements include:

* External dataset validation
* Larger and more diverse datasets
* Domain reputation features
* DNS features
* SSL/TLS certificate features
* Website-content analysis
* Probability calibration
* Model drift monitoring
* Periodic model retraining
* Deployment as a cloud API

---

## Project Status

### Completed

* [x] Dataset preprocessing
* [x] Feature engineering
* [x] Model training
* [x] Model comparison
* [x] Final model selection
* [x] Prediction pipeline
* [x] FastAPI backend
* [x] Streamlit dashboard
* [x] URL explanations
* [x] Permutation importance
* [x] Edge-case testing
* [x] Project documentation

---

## Disclaimer

This project is intended for educational and research purposes.

It should not be used as the sole security mechanism for deciding whether a website is safe.
