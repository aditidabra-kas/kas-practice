import requests
from bs4 import BeautifulSoup
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["scraper_db"]
collection = db["products"]

url = "https://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

products = []

for article in soup.find_all("article", class_="product_pod"):
    name = article.h3.a["title"]
    price = article.find("p", class_="price_color").text

    product = {
        "name": name.strip(),
        "price": price.strip()
    }

    products.append(product)

# Deduplicate by product name
unique_products = {p["name"]: p for p in products}.values()

collection.insert_many(list(unique_products))

print("Inserted:", len(list(unique_products)))