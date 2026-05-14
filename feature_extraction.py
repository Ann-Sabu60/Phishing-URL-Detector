from urllib.parse import urlparse
import re


def extract_features(url):

    features = []

    parsed = urlparse(url)

    domain = parsed.netloc

    # 1. UsingIP
    ip_pattern = re.compile(r'(\d{1,3}\.){3}\d{1,3}')

    features.append(
        1 if ip_pattern.search(domain) else 0
    )

    # 2. LongURL
    features.append(
        1 if len(url) > 75 else 0
    )

    # 3. ShortURL
    shortening_services = [
        "bit.ly",
        "tinyurl.com",
        "goo.gl",
        "t.co",
        "ow.ly"
    ]

    features.append(
        1 if any(service in url for service in shortening_services)
        else 0
    )

    # 4. Symbol@
    features.append(
        1 if '@' in url else 0
    )

    # 5. PrefixSuffix-
    features.append(
        1 if '-' in domain else 0
    )

    # 6. SubDomains
    features.append(
        1 if domain.count('.') > 2 else 0
    )

    # 7. HTTPS
    features.append(
        0 if parsed.scheme == "https" else 1
    )

    # 8. HTTPSDomainURL
    features.append(
        1 if "https" in domain else 0
    )

    return features