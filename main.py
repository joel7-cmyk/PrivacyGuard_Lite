from scanner import scan_website

print("🔐 PrivacyGuard Lite Scanner")
print("---------------------------")

url = input("Enter website URL: ")

result = scan_website(url)

print("\n=== SCAN REPORT ===")
print("URL:", result["url"])
print("SSL:", result["ssl"])
print("Score:", result["score"])

print("\nHeaders Issues:")
for h in result["headers"]:
    print("-", h)

print("\nCookies Issues:")
for c in result["cookies"]:
    print("-", c)

print("\nTrackers:")
for t in result["trackers"]:
    print("-", t)