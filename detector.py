from urllib.parse import urlparse
import ipaddress
SUSPICIOUS_KEYWORDS = [
    "login",
    "verify",
    "secure",
    "update",
    "signin",
    "account",
    "password",
    "bank",
    "confirm"
]

SHORTENERS = [
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "goo.gl",
    "is.gd"
]
SUSPICIOUS_TLDS = [
    ".xyz",
    ".top",
    ".tk",
    ".gq"
]
def has_suspicious_tld(domain):
    for tld in SUSPICIOUS_TLDS:
        if domain.endswith(tld):
            return True

    return False


def get_domain(url):
    """Extract the domain name from a URL."""
    parsed = urlparse(url)
    return (parsed.hostname or "").lower()

def is_valid_url(url):
    parsed = urlparse(url)

    return bool(parsed.scheme and parsed.netloc)

def has_ip(domain):
    """Check if the domain is an IP address."""
    try:
         ipaddress.ip_address(domain)
         return True
    except ValueError:
       return False
    
def is_long_url(url):
    return len(url) > 75  

def is_http(url):
    parsed = urlparse(url)
    return parsed.scheme == "http"

def has_at_symbol(url):
    return "@" in url

def has_hyphen(domain):
    return "-" in domain

def many_dots(domain):
    return domain.count(".") >= 3

def contains_keyword(url):
    url = url.lower()

    for word in SUSPICIOUS_KEYWORDS:
        if word in url:
            return True

    return False


def is_shortened(domain):
    return domain in SHORTENERS

def has_unusual_port(url):
    parsed = urlparse(url)

    if parsed.port is None:
        return False

    return parsed.port not in [80, 443]

def many_subdomains(domain):
    parts = domain.split(".")

    return len(parts) > 3
def analyze_url(url):
     if not is_valid_url(url):
        return {
            "score": 100,
            "result": "Invalid URL",
            "reasons": ["The URL format is invalid."]
        }
     domain = get_domain(url)

     score = 0
     reasons = []
   

     if has_ip(domain):
        score += 30
        reasons.append("Uses an IP address instead of a domain")

     if is_long_url(url):
        score += 15
        reasons.append("URL is too long")

     if is_http(url):
        score += 10
        reasons.append("Uses HTTP instead of HTTPS")
     if has_unusual_port(url):
        score += 15
        reasons.append("Uses an unusual port")
     if has_at_symbol(url):
        score += 25
        reasons.append("Contains @ symbol")

     if has_hyphen(domain):
        score += 10
        reasons.append("Contains hyphen (-) in domain")

     if many_dots(domain):
        score += 10
        reasons.append("Too many dots in domain")
     if many_subdomains(domain):
      score += 10
      reasons.append("Contains many subdomains")
     if contains_keyword(url):
        score += 15
        reasons.append("Contains suspicious keyword")
     if has_suspicious_tld(domain):
        score += 20
        reasons.append("Uses a suspicious domain extension")
     if is_shortened(domain):
        score += 20
        reasons.append("Uses URL shortening service")

     if score >= 60:
        result = "High Risk"
     elif score >= 30:
        result = "Suspicious"
     else:
        result = "Safe"

     return {
        "score": score,
        "result": result,
        "reasons": reasons
    }
if __name__ == "__main__":
    url = input("Enter URL: ")

    result = analyze_url(url)

    print(result)