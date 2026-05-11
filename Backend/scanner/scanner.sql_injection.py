import requests

def test_sql_injection(url):
    try:
        payload = "' OR '1'='1"
        test_url = url + "?id=" + payload
        res = requests.get(test_url, timeout=5)

        if "error" in res.text.lower():
            return True
    except:
        return False

    return False