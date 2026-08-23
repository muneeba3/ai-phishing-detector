import joblib
import pandas as pd


DATASET = "data/processed/phiusiil_enhanced.csv"
MODEL_FILE = "models/phishing_detector_rf.joblib"
FEATURE_FILE = "models/phishing_detector_features.joblib"


TEST_URLS = [
    "https://www.southbankmosaics.com",
    "https://www.brswimwear.com",
]


print("=" * 70)
print("CHECKING TRAINING SAMPLE PREDICTIONS")
print("=" * 70)


# ---------------------------------------------------------
# Load dataset
# ---------------------------------------------------------

df = pd.read_csv(DATASET)

# ---------------------------------------------------------
# Load model and feature list
# ---------------------------------------------------------

model = joblib.load(MODEL_FILE)
features = joblib.load(FEATURE_FILE)


print("\nNumber of model features:", len(features))


# ---------------------------------------------------------
# Check URLs
# ---------------------------------------------------------

for url in TEST_URLS:

    row = df[df["URL"] == url]

    if row.empty:
        print(f"\nURL not found: {url}")
        continue

    row = row.iloc[0]

    X = pd.DataFrame(
        [[row[feature] for feature in features]],
        columns=features
    )

    prediction = model.predict(X)[0]
    probabilities = model.predict_proba(X)[0]

    print("\n" + "-" * 70)

    print("URL:")
    print(url)

    print("\nActual label:")
    print(int(row["label"]))

    print("\nModel prediction:")
    print(int(prediction))

    print("\nProbabilities:")
    print(f"Legitimate: {probabilities[0]:.6f}")
    print(f"Phishing:   {probabilities[1]:.6f}")


print("\n" + "=" * 70)
print("CHECK COMPLETE")
print("=" * 70)