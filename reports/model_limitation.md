# Model Limitations

## 1. Dataset Dependence

The model's performance depends heavily on the dataset used for training and evaluation.

The reported **99.51% accuracy** is based on the project's held-out test set and does not guarantee the same performance on previously unseen real-world URLs.

## 2. URL-Based Analysis

The system analyses characteristics of the URL itself.

It does not independently verify:

* Website ownership
* Domain reputation
* Certificate validity
* Website content
* Page behaviour
* Redirect chains
* External threat-intelligence databases

A URL classified as legitimate should therefore not automatically be considered safe.

## 3. Possible False Positives

Testing demonstrated that some generic or unfamiliar URLs can receive high phishing probabilities because their structural characteristics resemble patterns learned from the training data.

For example, `https://example.com` was classified as phishing by the current model.

This should be treated as a model limitation rather than corrected through a hard-coded exception.

## 4. Dataset Distribution

Analysis of the processed dataset showed that many structurally simple HTTPS URLs were labelled as phishing.

Therefore, the model may learn patterns that do not perfectly represent the broader real-world distribution of legitimate and malicious websites.

## 5. No Hard-Coded Domain Allowlist

The application intentionally does not contain rules such as:

```text
if domain == "example.com":
    legitimate
```

Such rules would artificially improve individual test cases without improving the underlying machine-learning model.

## 6. Future Improvements

Potential future improvements include:

* Adding larger and more diverse datasets
* Using time-based validation
* Testing on completely external datasets
* Adding domain reputation information
* Adding DNS and certificate features
* Incorporating webpage-level features
* Calibrating prediction probabilities
* Evaluating precision-recall curves
* Monitoring model drift
* Periodically retraining the model

## Final Note

The project should be presented as a **machine-learning phishing URL detection prototype**, not as a production security system or a guarantee that a URL is safe.
