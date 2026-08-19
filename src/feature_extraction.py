from urllib.parse import urlparse


SUSPICIOUS_KEYWORDS = [
    "login",
    "signin",
    "verify",
    "verification",
    "account",
    "update",
    "secure",
    "password",
    "bank",
    "payment",
    "confirm",
]


def extract_features(url):
    parsed = urlparse(url)

    hostname = parsed.hostname or ""
    path = parsed.path or ""
    url_lower = url.lower()

    features = {
        # Basic URL characteristics
        "url_length": len(url),
        "hostname_length": len(hostname),
        "path_length": len(path),

        # Character counts
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "num_underscores": url.count("_"),
        "num_digits": sum(c.isdigit() for c in url),

        # Special characters
        "num_special_chars": sum(
            not c.isalnum() and c not in ".-:/"
            for c in url
        ),

        # Security-related features
        "has_https": int(parsed.scheme == "https"),
        "has_at_symbol": int("@" in url),
        "has_ip_address": int(
            hostname.replace(".", "").isdigit()
        ),

        # Suspicious URL characteristics
        "num_subdomains": max(0, hostname.count(".") - 1),

        "has_login_keyword": int(
            any(keyword in url_lower for keyword in ["login", "signin"])
        ),

        "has_verify_keyword": int(
            any(keyword in url_lower for keyword in ["verify", "verification"])
        ),

        "has_account_keyword": int(
            "account" in url_lower
        ),

        "has_payment_keyword": int(
            any(keyword in url_lower for keyword in ["payment", "bank"])
        ),

        "has_password_keyword": int(
            "password" in url_lower
        ),

        "has_secure_keyword": int(
            "secure" in url_lower
        ),
    }

    return features


if __name__ == "__main__":

    test_urls = [
        "https://example.com",
        "https://example.com/login",
        "http://192.168.1.10/login",
        "https://secure-account-example.com/verify",
    ]

    for url in test_urls:

        print("\n" + "=" * 60)
        print("URL:", url)
        print("=" * 60)

        features = extract_features(url)

        for name, value in features.items():
            print(f"{name:25} {value}")