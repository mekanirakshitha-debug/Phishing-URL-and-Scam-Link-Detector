# Phishing URL & Scam Link Detector
A rule-based Pyhton security tool that scans website URLs for common phishing patterns,calculates a risk score, and logs scan history locally.

## Features
- **Protocol Verification:** Checks whether the URL uses secure 'HTTPS' encryption.
- **Length & Structure Analysis:** Flags unusually long URLs (>75 characters),'@' symbol redirection tricks,and excessive subdomains.
- **Scam Keyword Detection:** Scans links for high-risk keywords (e.g.,'login,'verify','bank','kyc','free','winner').
- **Automated Logging:** Saves all scanned URLs,risk scores,and safety statuses into 'scan_history.txt' using Python file handling.

## Tech Stack
- **Language:** Python 3 (Core Pyhton using lists,loops,string methods,conditional logic,and file handling)

## How to Run
1. Download or clone this repository.
2. Open a terminal in the project folder and run:
   python detector.py
