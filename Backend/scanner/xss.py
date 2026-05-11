import requests

def test_xss(url):
    try:
        payload = "<script>alert(1)</script>"
        test_url = url + "?q=" + payload
        res = requests.get(test_url, timeout=5)

        if payload in res.text:
            return True
    except:
        return False

    return False