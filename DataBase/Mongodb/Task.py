from pymongo import MongoClient

MONGO_URI = "mongodb+srv://aditidabra753_db_user:PWgzIn1RS0uQnONJ@cluster0.iwojh3x.mongodb.net/"

client = MongoClient(MONGO_URI)

db = client["AI_DB"]

collection = db["products"]

products = [
    {"name":"MacBook Air","category":"Laptop","price":120000,"rating":4.8},
    {"name":"HP Pavilion","category":"Laptop","price":75000,"rating":4.4},
    {"name":"Dell Inspiron","category":"Laptop","price":68000,"rating":4.5},
    {"name":"Lenovo ThinkPad","category":"Laptop","price":95000,"rating":4.9},
    {"name":"Asus Vivobook","category":"Laptop","price":62000,"rating":4.3},
    {"name":"iPhone 16","category":"Phone","price":89000,"rating":4.8},
    {"name":"Samsung S25","category":"Phone","price":82000,"rating":4.7},
    {"name":"Google Pixel","category":"Phone","price":76000,"rating":4.6},
    {"name":"OnePlus 13","category":"Phone","price":65000,"rating":4.5},
    {"name":"Nothing Phone","category":"Phone","price":45000,"rating":4.4},
    {"name":"Logitech Mouse","category":"Accessory","price":900,"rating":4.6},
    {"name":"HP Mouse","category":"Accessory","price":700,"rating":4.2},
    {"name":"Mechanical Keyboard","category":"Accessory","price":3500,"rating":4.7},
    {"name":"Gaming Headset","category":"Accessory","price":4500,"rating":4.6},
    {"name":"USB Hub","category":"Accessory","price":1200,"rating":4.3},
    {"name":"Monitor 24 inch","category":"Monitor","price":15000,"rating":4.5},
    {"name":"Monitor 27 inch","category":"Monitor","price":24000,"rating":4.7},
    {"name":"Webcam HD","category":"Accessory","price":2500,"rating":4.2},
    {"name":"External SSD","category":"Storage","price":8500,"rating":4.8},
    {"name":"Portable HDD","category":"Storage","price":6000,"rating":4.4}
]

collection.delete_many({})

collection.insert_many(products)

print("20 Products Inserted Successfully!")

# ============================================================
# QUERY 1: Find all laptops
# ============================================================

print("\n----- Query 1: All Laptops -----")

for product in collection.find({"category": "Laptop"}):
    print(product)


# ============================================================
# QUERY 2: Find products with price greater than ₹50,000
# ============================================================

print("\n----- Query 2: Products with Price > 50000 -----")

for product in collection.find({"price": {"$gt": 50000}}):
    print(product)


# ============================================================
# QUERY 3: Find products with rating greater than 4.5
# ============================================================

print("\n----- Query 3: Products with Rating > 4.5 -----")

for product in collection.find({"rating": {"$gt": 4.5}}):
    print(product)


# ============================================================
# QUERY 4: Display only Name and Price
# ============================================================

print("\n----- Query 4: Name and Price Only -----")

for product in collection.find(
    {},
    {
        "_id": 0,
        "name": 1,
        "price": 1
    }
):
    print(product)


# ============================================================
# QUERY 5: Update MacBook Air Price
# ============================================================

print("\n----- Query 5: Update Product Price -----")

result = collection.update_one(
    {"name": "MacBook Air"},
    {
        "$set": {
            "price": 125000
        }
    }
)

print("Matched Documents :", result.matched_count)
print("Modified Documents:", result.modified_count)


# ============================================================
# QUERY 6: Delete HP Mouse
# ============================================================

print("\n----- Query 6: Delete Product -----")

result = collection.delete_one(
    {
        "name": "HP Mouse"
    }
)

print("Deleted Documents:", result.deleted_count)


# ============================================================
# QUERY 7: Create an Index on Category
# ============================================================

print("\n----- Query 7: Create Index -----")

index_name = collection.create_index("category")

print("Index Created:", index_name)



