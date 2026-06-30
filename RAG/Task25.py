from fastmcp import FastMCP

mcp = FastMCP("Product Server")

products = {
    "Laptop A": 999,
    "Phone B": 699,
    "Headphones C": 199,
}

@mcp.tool()
def get_product_price(product_name: str) -> str:
    """Return the price of a product."""
    price = products.get(product_name)
    if price is None:
        return "Product not found."
    return f"{product_name} costs ${price}"

if __name__ == "__main__":
    mcp.run()
    
