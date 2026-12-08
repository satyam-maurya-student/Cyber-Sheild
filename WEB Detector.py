import re
from urllib.parse import urlparse

def check_url(url):
    score = 0
    reasons = []

    parsed = urlparse(url)

    # Rule 1: Uses HTTP instead of HTTPS
    if parsed.scheme != "https":
        score += 20
        reasons.append("Website is not using HTTPS.")

    # Rule 2: Very long URL
    if len(url) > 75:
        score += 15
        reasons.append("URL is unusually long.")

    # Rule 3: Contains '@'
    if '@' in url:
        score += 20
        reasons.append("URL contains '@' which can hide the real destination.")

    # Rule 4: Too many hyphens
    if parsed.netloc.count('-') >= 2:
        score += 10
        reasons.append("Domain contains multiple hyphens.")

    # Rule 5: Uses an IP address instead of a domain
    ip_pattern = r"^\d{1,3}(\.\d{1,3}){3}$"
    if re.match(ip_pattern, parsed.netloc):
        score += 25
        reasons.append("Website uses an IP address instead of a domain name.")

    # Rule 6: Suspicious keywords
    suspicious = [
        "login",
        "verify",
        "secure",
        "update",
        "bank",
        "wallet",
        "otp",
        "free",
        "gift"
    ]

    for word in suspicious:
        if word in url.lower():
            score += 5
            reasons.append(f"Contains suspicious keyword: {word}")

    # Limit score to 100
    score = min(score, 100)

    # Verdict
    if score < 30:
        verdict = "LOW RISK ✅"
    elif score < 60:
        verdict = "MEDIUM RISK ⚠"
    else:
        verdict = "HIGH RISK 🚨"

    return score, verdict, reasons


# -------------------------
# Main Program
# -------------------------
print("=" * 50)
print(" CyberShield AI - URL Safety Checker ")
print("=" * 50)

url = input("Enter Website URL: ")

score, verdict, reasons = check_url(url)

print("\nResult")
print("-" * 50)
print(f"Risk Score : {score}/100")
print(f"Verdict    : {verdict}")

print("\nReasons:")
if reasons:
    for r in reasons:
        print("•", r)
else:
    print("No suspicious signs detected.")
