import requests
from bs4 import BeautifulSoup


def scan_website(url):
 import requests
from bs4 import BeautifulSoup


def scan_website(url):
    result = {
        "url": url,
        "ssl": "Unknown",
        "headers": [],
        "trackers": [],
        "cookies": [],
        "score": 0
    }

    try:
        response = requests.get(url)

        # SSL check
        if url.startswith("https"):
            result["ssl"] = "Secure"
            result["score"] += 10
        else:
            result["ssl"] = "Not Secure"
            result["score"] += 30

        # Headers check
        headers = response.headers

        if "Content-Security-Policy" not in headers:
            result["headers"].append("Missing CSP")
            result["score"] += 10

        if "Strict-Transport-Security" not in headers:
            result["headers"].append("Missing HSTS")
            result["score"] += 10

        # Cookies check
        for cookie in response.cookies:
            if not cookie.secure:
                result["cookies"].append(cookie.name + " not secure")
                result["score"] += 5

        # Parse website HTML
        soup = BeautifulSoup(response.text, "html.parser")
        scripts = soup.find_all("script")

        # Tracker detection (BASIC)
        tracker_keywords = [
            "google-analytics",
            "facebook.net",
            "doubleclick",
            "hotjar",
            "tiktok",
            "segment",
            "mixpanel"
        ]

        for s in scripts:
            s_text = str(s).lower()

            for keyword in tracker_keywords:
                if keyword in s_text:
                    if keyword not in result["trackers"]:
                        result["trackers"].append(keyword)
                        result["score"] += 10

        # Risk level system
        if result["score"] <= 20:
            result["risk"] = "LOW 🟢"
        elif result["score"] <= 50:
            result["risk"] = "MEDIUM 🟡"
        else:
            result["risk"] = "HIGH 🔴"

    except:
        result["error"] = "Failed to scan website"

    return result