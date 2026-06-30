import requests
import time

url = "https://dummyjson.com/products"

for attempt in range(3):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        print(response.json())
        break
    except requests.RequestException:
        print("Retrying...")
        time.sleep(2)
else:
    print("Request failed after 3 attempts.")
    

try:
    response = requests.get(url)

    if response.status_code == 200:
        print(response.json())
    else:
        print("API Error:", response.status_code)

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection failed")