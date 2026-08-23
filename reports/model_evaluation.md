# Day 2 — Machine Learning Evaluation

## Project

Phishing URL Detector

## Objective

The objective of Day 2 was to train and evaluate multiple machine learning
classifiers for phishing URL detection and select the best-performing model
for the detection pipeline.

---

## Dataset

Enhanced dataset:

`data/processed/phiusiil_enhanced.csv`

Dataset shape:

- Samples: 235,370
- Columns: 41
- Model features: 22

### Target labels

The project uses:

- `0` = Legitimate
- `1` = Phishing

### Label distribution

| Class | Samples |
|---|---:|
| Legitimate | 134,850 |
| Phishing | 100,520 |
| **Total** | **235,370** |

---

## Train/Test Split

The dataset was divided using an 80/20 stratified split.

| Dataset | Samples |
|---|---:|
| Training | 188,296 |
| Testing | 47,074 |

Stratification was used to preserve the class distribution between the
training and testing datasets.

---

## Models Evaluated

Three classifiers were trained and evaluated:

1. Logistic Regression
2. Random Forest
3. HistGradientBoosting

All models were evaluated using the same train/test split.

---

# Model Performance

| Model | Accuracy | Precision | Recall | F1 Score |
|---|---:|---:|---:|---:|
| **HistGradientBoosting** | **99.51%** | **99.74%** | **99.11%** | **99.43%** |
| Random Forest | 99.48% | 99.72% | 99.05% | 99.39% |
| Logistic Regression | 86.73% | 96.91% | 71.20% | 82.09% |

---

## Logistic Regression

### Performance

- Accuracy: 86.73%
- Precision: 96.91%
- Recall: 71.20%
- F1 Score: 82.09%

### Confusion Matrix

```text
[[26514   456]
 [ 5790 14314]]