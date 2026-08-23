import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from predict import predict_url


TEST_URLS = [
    # Legitimate
    "https://www.southbankmosaics.com",
    "https://www.brswimwear.com",
    "https://www.wikipedia.org",
    "https://www.microsoft.com",
    "https://www.bbc.co.uk",

    # Suspicious
    "http://192.168.1.10/login",
    "https://secure-account-example.com/verify",
    "http://example.com/login",
    "https://example.com/verify-account",
    "http://192.168.0.1/password",
]


for url in TEST_URLS:

    result = predict_url(url)

    print("-" * 70)
    print(f"URL: {url}")
    print(f"Prediction: {result['prediction']}")
    print(
        f"Phishing: "
        f"{result['phishing_probability'] * 100:.2f}%"
    )
    print(
        f"Legitimate: "
        f"{result['legitimate_probability'] * 100:.2f}%"
    )