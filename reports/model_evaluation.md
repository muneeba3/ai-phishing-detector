#  Model Evaluation

## Overview
 focused on training and comparing multiple machine learning models for phishing URL classification.

The dataset contained **235,370 samples** and **22 model features**.

### Dataset Distribution

| Label | Meaning    | Samples |
| ----- | ---------- | ------: |
| 0     | Legitimate | 134,850 |
| 1     | Phishing   | 100,520 |

The data was divided into:

* Training set: 188,296 samples
* Testing set: 47,074 samples

## Models Evaluated

Three machine learning models were compared:

1. Logistic Regression
2. Random Forest
3. HistGradientBoosting

## Results

| Model                | Accuracy | Precision | Recall |     F1 |
| -------------------- | -------: | --------: | -----: | -----: |
| HistGradientBoosting |   99.51% |    99.74% | 99.11% | 99.43% |
| Random Forest        |   99.48% |    99.72% | 99.05% | 99.39% |
| Logistic Regression  |   86.73% |    96.91% | 71.20% | 82.09% |

## Selected Model

The **HistGradientBoosting** model was selected as the final model because it achieved the highest F1 score and accuracy among the evaluated models.

### Final Test Performance

* Accuracy: **99.51%**
* Precision: **99.74%**
* Recall: **99.11%**
* F1 Score: **99.43%**

### Confusion Matrix

```text
[[26918    52]
 [  178 19926]]
```

This represents:

* 26,918 legitimate URLs correctly classified
* 19,926 phishing URLs correctly classified
* 52 legitimate URLs incorrectly classified as phishing
* 178 phishing URLs incorrectly classified as legitimate

## Saved Model Files

The trained model and feature list were saved as:

```text
models/phishing_detector_model.joblib
models/phishing_detector_features.joblib
models/model_comparison.csv
```

## Important Evaluation Note

These results represent performance on the project's held-out test set. They should not be interpreted as guaranteed real-world phishing-detection accuracy.
