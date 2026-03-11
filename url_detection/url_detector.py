import re
from urllib.parse import urlparse
from url_detection.trusted_domains import trusted_domains


def extract_domain(url):

    parsed = urlparse(url)

    return parsed.netloc.lower()



def check_trusted_domain(url):

    domain = extract_domain(url)

    for trusted in trusted_domains:

        if trusted in domain:
            return True

    return False



def detect_ip_address(url):

    ip_pattern = r"\d+\.\d+\.\d+\.\d+"

    return bool(re.search(ip_pattern, url))



def suspicious_keywords(url):

    keywords = [
    "login","verify","secure","update",
    "account","bank","confirm","password"
    ]

    for k in keywords:
        if k in url.lower():
            return True

    return False



def url_length_check(url):

    return len(url) > 75



def check_https(url):

    return url.startswith("https://")

def analyze_url(url):

    score = 0

    if not check_https(url):
        score += 1

    if url_length_check(url):
        score += 1

    if detect_ip_address(url):
        score += 2

    if suspicious_keywords(url):
        score += 1

    if not check_trusted_domain(url):
        score += 2

    if score >= 3:
        return "Phishing URL", score

    return "Legitimate URL", score