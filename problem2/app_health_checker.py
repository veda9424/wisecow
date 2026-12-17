import sys
import requests

def check(url, timeout=5):
    try:
        r = requests.get(url, timeout=timeout)
        if 200 <= r.status_code < 400:
            return f"UP ({r.status_code}): {url}"
        return f"DOWN (status {r.status_code}): {url}"
    except requests.RequestException as e:
        return f"DOWN (unreachable): {url} - {e}"

if __name__ == "__main__":
    for u in sys.argv[1:] or ["https://example.com"]:
        print(check(u))
