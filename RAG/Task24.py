from openai import OpenAI

client = OpenAI()

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_product_price",
            "description": "Returns the price of a product",
            "parameters": {
                "type": "object",
                "properties": {
                    "product_name": {
                        "type": "string",
                        "description": "Name of the product"
                    }
                },
                "required": ["product_name"]
            }
        }
    }
]

response = client.responses.create(
    model="gpt-4.1",
    input="What is the price of Laptop A?",
    tools=tools
)

products = {
    "Laptop A": 999,
    "Phone B": 699
}

def get_product_price(product_name):
    return products.get(product_name, "Product not found")