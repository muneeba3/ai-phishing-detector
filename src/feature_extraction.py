import re
from urllib.parse import urlparse


# =========================================================
# SUSPICIOUS URL KEYWORDS
# =========================================================

SUSPICIOUS_KEYWORDS = {
    "login": "has_login_keyword",
    "verify": "has_verify_keyword",
    "account": "has_account_keyword",
    "payment": "has_payment_keyword",
    "password": "has_password_keyword",
    "secure": "has_secure_keyword",
}


# =========================================================
# IP ADDRESS DETECTION
# =========================================================

def is_ip_address(hostname):
    """
    Check whether hostname is an IPv4 address.
    """

    if not hostname:
        return False

    ipv4_pattern = r"^(?:\d{1,3}\.){3}\d{1,3}$"

    return bool(re.match(ipv4_pattern, hostname))


# =========================================================
# FEATURE EXTRACTION
# =========================================================

def extract_features(url):
    """
    Extract custom URL features.

    This function is used by both:
        - build_enhanced_dataset.py
        - predict.py

    The same function must be used during training
    and prediction.
    """

    # -----------------------------------------------------
    # Normalise URL
    # -----------------------------------------------------

    url = str(url).strip()

    parsed = urlparse(url)

    hostname = parsed.hostname or ""
    path = parsed.path or ""
    query = parsed.query or ""

    url_lower = url.lower()

    # -----------------------------------------------------
    # Basic URL features
    # -----------------------------------------------------

    url_length = len(url)

    hostname_length = len(hostname)

    path_length = len(path)

    num_dots = url.count(".")

    num_hyphens = url.count("-")

    num_underscores = url.count("_")

    num_digits = sum(
        char.isdigit()
        for char in url
    )

    # -----------------------------------------------------
    # Special characters
    # -----------------------------------------------------

    num_special_chars = sum(
        not char.isalnum()
        for char in url
    )

    # -----------------------------------------------------
    # Security features
    # -----------------------------------------------------

    has_https = int(
        parsed.scheme.lower() == "https"
    )

    has_at_symbol = int(
        "@" in url
    )

    has_ip_address = int(
        is_ip_address(hostname)
    )

    # -----------------------------------------------------
    # Subdomains
    # -----------------------------------------------------

    hostname_parts = [
        part
        for part in hostname.split(".")
        if part
    ]

    if len(hostname_parts) > 2:
        num_subdomains = len(hostname_parts) - 2
    else:
        num_subdomains = 0

    # -----------------------------------------------------
    # Query features
    # -----------------------------------------------------

    has_query = int(
        bool(query)
    )

    query_length = len(query)

    # -----------------------------------------------------
    # Obfuscation
    # -----------------------------------------------------

    suspicious_chars = [
        "@",
        "%",
        "\\",
    ]

    num_obfuscated_chars = sum(
        url.count(char)
        for char in suspicious_chars
    )

    has_obfuscation = int(
        num_obfuscated_chars > 0
    )

    if url_length > 0:
        obfuscation_ratio = (
            num_obfuscated_chars / url_length
        )
    else:
        obfuscation_ratio = 0.0

    # -----------------------------------------------------
    # Suspicious keywords
    # -----------------------------------------------------

    keyword_features = {}

    for keyword, feature_name in SUSPICIOUS_KEYWORDS.items():

        keyword_features[feature_name] = int(
            keyword in url_lower
        )

    # -----------------------------------------------------
    # Return all features
    # -----------------------------------------------------

    return {

        "url_length": url_length,
        "hostname_length": hostname_length,
        "path_length": path_length,

        "num_dots": num_dots,
        "num_hyphens": num_hyphens,
        "num_underscores": num_underscores,
        "num_digits": num_digits,
        "num_special_chars": num_special_chars,

        "has_https": has_https,
        "has_at_symbol": has_at_symbol,
        "has_ip_address": has_ip_address,
        "num_subdomains": num_subdomains,

        "has_query": has_query,
        "query_length": query_length,

        "has_obfuscation": has_obfuscation,
        "num_obfuscated_chars": num_obfuscated_chars,
        "obfuscation_ratio": obfuscation_ratio,

        **keyword_features,
    }


# =========================================================
# PRINT FEATURES
# =========================================================

def print_features(url):

    features = extract_features(url)

    print("=" * 60)
    print(f"URL: {url}")
    print("=" * 60)

    for feature, value in features.items():
        print(f"{feature:30} {value}")


# =========================================================
# TEST
# =========================================================

if __name__ == "__main__":

    test_urls = [
        "https://example.com",
        "https://example.com/login",
        "http://192.168.1.10/login",
        "https://secure-account-example.com/verify",
        "https://www.southbankmosaics.com",
        "https://www.brswimwear.com",
    ]

    for url in test_urls:

        print_features(url)
        print()