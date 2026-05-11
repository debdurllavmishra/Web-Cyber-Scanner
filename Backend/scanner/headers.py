import requests

def check_headers(url):
    issues = []

    try:
        res = requests.get(url, timeout=5)
        headers = res.headers

        if 'X-Frame-Options' not in headers:
            issues.append("Missing X-Frame-Options")

        if 'Content-Security-Policy' not in headers:
            issues.append("Missing CSP")
    except:
        issues.append("Could not analyze headers")

    return issues