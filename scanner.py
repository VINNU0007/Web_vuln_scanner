import requests
from bs4 import BeautifulSoup
from payloads import SQLI_PAYLOADS, XSS_PAYLOADS
from checks import check_sqli, check_xss


def scan_url(url):
    print(f"\n🔍 Scanning: {url}")

    try:
        response = requests.get(url, timeout=5)
    except requests.exceptions.RequestException as e:
        print("❌ Connection failed:", e)
        return

    # -------------------------------
    # Security Headers Check
    # -------------------------------
    headers = response.headers

    if "Content-Security-Policy" not in headers:
        print("⚠️ Missing Content-Security-Policy header")

    if "X-Frame-Options" not in headers:
        print("⚠️ Missing X-Frame-Options header")

    # -------------------------------
    # Parse HTML Forms
    # -------------------------------
    soup = BeautifulSoup(response.text, "html.parser")
    forms = soup.find_all("form")

    print(f"📄 Forms found: {len(forms)}")

    for form in forms:
        try:
            action = form.get("action")
            method = form.get("method", "get").lower()

            # FIX: handle missing or relative action
            if not action or action.startswith("#"):
                action = url
            elif action.startswith("/"):
                action = url.rstrip("/") + action

            inputs = form.find_all("input")

            # -------------------------------
            # SQL Injection Test
            # -------------------------------
            for payload in SQLI_PAYLOADS:
                data = {}

                for input_tag in inputs:
                    name = input_tag.get("name")
                    if name:
                        data[name] = payload

                try:
                    if method == "post":
                        r = requests.post(action, data=data, timeout=5)
                    else:
                        r = requests.get(action, params=data, timeout=5)

                    if check_sqli(r.text):
                        print("🚨 Possible SQL Injection detected")
                        break

                except requests.exceptions.RequestException:
                    continue

            # -------------------------------
            # XSS Test
            # -------------------------------
            for payload in XSS_PAYLOADS:
                data = {}

                for input_tag in inputs:
                    name = input_tag.get("name")
                    if name:
                        data[name] = payload

                try:
                    r = requests.get(action, params=data, timeout=5)

                    if check_xss(r.text, payload):
                        print("🚨 Possible XSS vulnerability detected")
                        break

                except requests.exceptions.RequestException:
                    continue

        except Exception as e:
            print("⚠️ Error processing form:", e)


def main():
    print("🚀 Web Vulnerability Scanner Started")

    try:
        with open("targets.txt") as f:
            targets = f.read().splitlines()
    except FileNotFoundError:
        print("❌ targets.txt not found")
        return

    if not targets:
        print("❌ No targets to scan")
        return

    for target in targets:
        scan_url(target)


if __name__ == "__main__":
    main()
