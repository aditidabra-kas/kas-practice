import requests
import base64

API_KEY = "YOUR_ZYTE_API_KEY"

url = "https://httpbin.org/html"

response = requests.post(
    "https://api.zyte.com/v1/extract",
    auth=(API_KEY, ""),
    json={
        "url": url,
        "httpResponseBody": True
    }
)

print(response.status_code)
print(response.json())

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
except requests.RequestException:
    # Fallback to Zyte API
    response = requests.post(
        "https://api.zyte.com/v1/extract",
        auth=(API_KEY, ""),
        json={"url": url, "httpResponseBody": True}
    )