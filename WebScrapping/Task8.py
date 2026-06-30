from bs4 import BeautifulSoup

html = """
<div class="product">
<h2>MacBook Air</h2>
<p class="price">$1200</p>
<p class="rating">4.8</p>
</div>

<div class="product">
<h2>iPhone 16</h2>
<p class="price">$999</p>
<p class="rating">4.7</p>
</div>
"""

soup = BeautifulSoup(html, "html.parser")

products = []

for product in soup.find_all("div", class_="product"):
    products.append({
        "name": product.find("h2").text,
        "price": product.find("p", class_="price").text,
        "rating": product.find("p", class_="rating").text
    })

print(products)