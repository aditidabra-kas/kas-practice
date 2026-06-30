import os

os.environ["OPENAI_API_KEY"] = "Your key here"
from openai import OpenAI

client = OpenAI()

products = [
    "Apple iPhone 16 with A18 chip and 48MP camera.",
    "Nike Air Max running shoes with foam cushioning.",
    "Samsung 55-inch OLED Smart TV with Dolby Vision.",
    "Logitech MX Master 3S wireless mouse.",
    "Dell XPS 13 laptop with Intel Core Ultra processor."
]

for product in products:

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role":"system",
                "content":"You summarize products in one sentence."
            },
            {
                "role":"user",
                "content":product
            }
        ]
    )

    print(response.choices[0].message.content)
    