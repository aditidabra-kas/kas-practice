import json
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(message)s"
)


def clean_products(products):

    cleaned_products = []
    removed_products = 0

    for product in products:

        try:

            if not product.get("name"):
                removed_products += 1
                continue

            if product.get("price") is None:
                removed_products += 1
                continue

            cleaned_products.append(product)

        except Exception as e:
            logging.error(f"Error processing product: {e}")

    return cleaned_products, removed_products


def generate_report(products, removed):

    print("\n===== PRODUCT REPORT =====")

    print(f"Valid Products: {len(products)}")
    print(f"Removed Products: {removed}")

    total_value = sum(product["price"] for product in products)

    print(f"Total Inventory Value: ₹{total_value}")

    average_price = total_value / len(products)

    print(f"Average Price: ₹{average_price:.2f}")

    expensive_product = max(products, key=lambda x: x["price"])

    print(
        f"Most Expensive Product: "
        f"{expensive_product['name']} "
        f"(₹{expensive_product['price']})"
    )


def main():

    try:

        with open("products.json", "r") as file:
            products = json.load(file)

        logging.info("JSON file loaded successfully")

        cleaned_products, removed = clean_products(products)

        generate_report(cleaned_products, removed)

    except FileNotFoundError:
        logging.error("products.json not found")

    except json.JSONDecodeError:
        logging.error("Invalid JSON format")

    except Exception as e:
        logging.error(f"Unexpected Error: {e}")


if __name__ == "__main__":
    main()