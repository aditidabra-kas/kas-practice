from concurrent.futures import ThreadPoolExecutor

def summarize(product):
    # API call
    return product

products = ["A", "B", "C", "D"]

with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(summarize, products))

print(results)