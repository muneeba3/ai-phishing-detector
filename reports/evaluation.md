#  Evaluation, Explainability and Edge Testing

## Overview

 focused on validating the complete phishing URL detection application and improving model interpretability.

The system was tested across the command-line predictor, FastAPI backend, Streamlit interface, and edge-case test suite.

## Explainability

Permutation importance was calculated to identify which features contributed most strongly to model performance.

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

The results show that URL structure and length-related characteristics were particularly influential for this trained model.

The permutation-importance results were saved to:

```text
models/permutation_importance.csv
```

## Edge-Case Testing

The project included 12 URL test cases.

### Test Summary

* Tests completed successfully: **12**
* Tests failed: **0**

### Legitimate Examples

```text
https://www.microsoft.com
https://www.wikipedia.org
https://www.bbc.co.uk
```

These were classified as legitimate with very low phishing probabilities.

### Phishing Examples

```text
http://192.168.1.10/login
http://192.168.0.1/password
http://secure-account-example.com/verify
http://example.com/login
https://example.com/verify-account
```

These were classified as phishing by the trained model.

## Application Testing

The complete application was tested through:

### Command Line

```text
python src\predict.py "<URL>"
```

### FastAPI

```text
python -m uvicorn src.api:app --reload
```

### Streamlit

The Streamlit dashboard successfully displayed:

* URL prediction
* Risk score
* Risk level
* Phishing probability
* Legitimate probability
* URL characteristics
* Model interpretability
* Explanation

## Conclusion

The testing confirmed that the main application components work together successfully.

The project now provides a complete machine-learning workflow from URL feature extraction and model prediction through API serving, dashboard visualization, explainability, and edge-case testing.
