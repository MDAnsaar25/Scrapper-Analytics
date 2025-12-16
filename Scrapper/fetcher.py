import requests
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://google.com"
}

def fetch_html(url, delay=1):
    time.sleep(delay)
    response = requests.get(url, headers=HEADERS, timeout=10)
    response.raise_for_status()
    return response.text
