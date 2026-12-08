# CyberShield AI – URL Safety Checker

A simple, beginner-friendly command-line tool that analyzes a website URL and gives it a **risk score (0–100)** based on common phishing and scam indicators. It also explains *why* a URL looks suspicious.

> ⚠️ **Disclaimer:** This is an educational, rule-based tool. It does not check live threat databases or the actual page content. A "LOW RISK" result does not guarantee a site is safe, and a "HIGH RISK" result does not prove it is malicious. Always use caution with unfamiliar links.

---

## Features

- Rule-based URL analysis with no external dependencies
- Risk score from 0 to 100
- Clear verdict: Low, Medium, or High risk
- Human-readable reasons for every point added to the score
- Works fully offline

---

## Requirements

- Python 3.6 or higher
- No third-party packages (uses only the built-in `re` and `urllib.parse` modules)

---

## How to Run

1. Save the script (e.g. `WEB_Detector.py`).
2. Open a terminal in the same folder.
3. Run:

```bash
python WEB_Detector.py
```

4. Enter a URL when prompted:

```
Enter Website URL: http://secure-login-bank-update.com/verify
```

---

## Example Output

```
==================================================
 CyberShield AI - URL Safety Checker
==================================================
Enter Website URL: http://secure-login-bank-update.com/verify

Result
--------------------------------------------------
Risk Score : 60/100
Verdict    : HIGH RISK 🚨

Reasons:
• Website is not using HTTPS.
• Domain contains multiple hyphens.
• Contains suspicious keyword: login
• Contains suspicious keyword: verify
• Contains suspicious keyword: secure
• Contains suspicious keyword: update
• Contains suspicious keyword: bank
```

---

## Detection Rules

| # | Rule | Points |
|---|------|--------|
| 1 | URL does not use HTTPS | +20 |
| 2 | URL is longer than 75 characters | +15 |
| 3 | URL contains an `@` symbol (can hide the real destination) | +20 |
| 4 | Domain contains 2 or more hyphens | +10 |
| 5 | Domain is a raw IP address (e.g. `192.168.1.1`) | +25 |
| 6 | Each suspicious keyword found in the URL | +5 each |

**Suspicious keywords:** `login`, `verify`, `secure`, `update`, `bank`, `wallet`, `otp`, `free`, `gift`

The total score is capped at **100**.

---

## Risk Levels

| Score | Verdict |
|-------|---------|
| 0 – 29 | LOW RISK ✅ |
| 30 – 59 | MEDIUM RISK ⚠ |
| 60 – 100 | HIGH RISK 🚨 |

---

## Project Structure

```
.
├── WEB_Detector.py   # Main script
└── README.md         # This file
```

---

## Known Limitations

- **Heuristic only:** It relies on simple patterns, not real threat intelligence.
- **Keyword matching is substring-based:** a word like `free` will also match inside unrelated words (e.g. `freelance`), which can cause false positives.
- **No input validation:** a URL entered without a scheme (e.g. `example.com`) will be treated as non-HTTPS and may not be parsed as expected. Include `http://` or `https://`.
- **IP detection** only covers IPv4 addresses without a port number.
- Does not detect lookalike domains (e.g. `paypa1.com`), URL shorteners, or newly registered domains.

---

## Ideas for Future Improvements

- Auto-add `https://` handling for URLs without a scheme
- Match keywords against domain/path tokens instead of substrings
- Detect URL shorteners (bit.ly, tinyurl, etc.)
- Flag suspicious TLDs (`.xyz`, `.top`, etc.) and lookalike domains
- Check IPv4 with ports and IPv6 addresses
- Integrate a threat-intelligence API (e.g. Google Safe Browsing)
- Add a GUI or web interface
- Support batch scanning from a file

---

## License

This project is intended for educational use. Add a license of your choice (e.g. MIT) if you plan to share or distribute it.
