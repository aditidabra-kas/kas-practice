from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()


client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

products = [
    "Apple iPhone 15 Pro",
    "Samsung Galaxy S25",
    "Sony Headphones",
    "Gaming Mouse",
    "Mechanical Keyboard",
    "Dell Laptop",
    "Nike Running Shoes",
    "Adidas Sneakers",
    "Leather Wallet",
    "Bluetooth Speaker"
]

embeddings = []

for product in products:

    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=product
    )

    vector = response.data[0].embedding

    embeddings.append({
        "text": product,
        "embedding": vector
    })

print("Generated", len(embeddings), "embeddings")

print(embeddings[0])