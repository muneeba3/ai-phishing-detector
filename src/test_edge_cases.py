from predict import predict_url


TEST_URLS = [
    # Clearly legitimate
    "https://www.microsoft.com",
    "https://www.wikipedia.org",
    "https://www.bbc.co.uk",

    # Clearly suspicious
    "http://192.168.1.10/login",
    "http://192.168.0.1/password",
    "http://secure-account-example.com/verify",

    # Suspicious URL patterns
    "http://example.com/login",
    "https://example.com/verify-account",

    # URL structure edge cases
    "https://example.com",
    "https://example.com/",
    "https://example.com/login",
    "https://example.com/account/password",
]


def main():

    print("=" * 80)
    print("PHISHING URL DETECTOR — EDGE CASE TESTING")
    print("=" * 80)

    passed = 0
    failed = 0

    for url in TEST_URLS:

        print("\n" + "-" * 80)
        print(f"URL: {url}")

        try:

            result = predict_url(url)

            print(f"Prediction: {result['prediction']}")
            print(f"Risk score: {result['risk_score']}/100")
            print(f"Risk level: {result['risk_level']}")
            print(
                f"Phishing probability: "
                f"{result['phishing_probability'] * 100:.2f}%"
            )

            passed += 1

        except Exception as error:

            print(f"ERROR: {error}")
            failed += 1

    print("\n" + "=" * 80)
    print("EDGE CASE TEST SUMMARY")
    print("=" * 80)

    print(f"Tests completed successfully: {passed}")
    print(f"Tests failed:                 {failed}")

    if failed == 0:
        print("\nAll edge-case tests completed successfully.")

    else:
        print("\nSome tests failed. Review the errors above.")

    print("=" * 80)


if __name__ == "__main__":
    main()