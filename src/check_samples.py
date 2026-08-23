import pandas as pd
from sklearn.model_selection import train_test_split

DATASET = "data/processed/phiusiil_enhanced.csv"

TEST_URLS = [
    "https://www.southbankmosaics.com",
    "https://www.brswimwear.com",
]

print("=" * 70)
print("CHECKING SAMPLE LOCATIONS")
print("=" * 70)

df = pd.read_csv(DATASET)

# Same split configuration used during training
train_df, test_df = train_test_split(
    df,
    test_size=0.20,
    random_state=42,
    stratify=df["label"],
)

print("\nTraining samples:", len(train_df))
print("Testing samples: ", len(test_df))

print("\n" + "=" * 70)
print("URL LOCATIONS")
print("=" * 70)

for url in TEST_URLS:

    in_train = url in set(train_df["URL"])
    in_test = url in set(test_df["URL"])

    original = df[df["URL"] == url]

    print(f"\nURL: {url}")

    if len(original) == 0:
        print("NOT FOUND")
        continue

    print("Dataset label:", int(original.iloc[0]["label"]))
    print("In training:  ", in_train)
    print("In testing:   ", in_test)