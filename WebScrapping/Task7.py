import requests

url = "https://www.giva.co/collections/diamond-collection?gad_source=1&gad_campaignid=23284387867&gbraid=0AAAAAqEZau4Z3HiuO7zAjb_VEI17ZlT8s&gclid=CjwKCAjw0o3SBhBVEiwAh28-jdhYGd0BaS0VB3a2vBi33I8wnpYGdXgUKIwwxB-gxDi_kIl632ElXhoCPWYQAvD_BwE"

response = requests.get(url)

print("Status Code:")
print(response.status_code)

print("\nHeaders:")

for key, value in response.headers.items():
    print(f"{key}: {value}")