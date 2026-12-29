suspicious_words = ["login","verify","bank","free","winner","kyc","update","offer","urgent"]
url = input("Enter the website URL to scan:")
risk_score = 0
reasons = []

# 1. Check HTTPS
if not url.startswith("https://"):
    risk_score = risk_score + 1
    reasons.append("Website does not use secure HTTPS protocol.")
# 2. Check URL Length
if len(url) > 75:
    risk_score = risk_score + 1
    reasons.append("URL is usually long (over 75 characters).")
# 3. Check '@' symbol
if "@" in url:
    risk_score = risk_score + 2
    reasons.append("Contains '@' symbol, which can redirect to a fake site.")
# 4. Check Suspicious Keywords
for word in suspicious_words:
    risk_score = risk_score + 1
    reasons.append(f"Contains suspious keyword: '{word}'")
# 5. Check too many dots (subdomains)
if url.count(".")  > 3:
    risk_score = risk_score + 1
    reasons.append("Contains too many dots/subdomains.")

print("\n--- Phishing Scan Report ---")
if risk_score == 0:
    status = "SAFE (Low Risk)"
elif risk_score <= 2:
    status = "SUSPICIOUS (Medium Risk)"
else:
    status = "DANGEROUS - Likely Phishing Link (High Risk)"
print(f"URL Scanned: {url}")
print(f"Risk Score: { risk_score}")
print(f"Status: {status}")
if len(reasons) > 0:
    print("\nWarning Reasons Found:")
    for r in reasons:
        print(f"- {r}")
# Save scan result to a text file (File Handling)
file = open("scan_history.txt", "a")
file.write(f"URL: {url} | Risk Score: {risk_score} | Status: {status}\n")
file.close()
print("\nResult saved to scan_history.txt")        
