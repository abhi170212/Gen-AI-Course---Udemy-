
print("\n===== PYTHON DICTIONARY METHODS DEMO =====\n")

# ------------------------------------------
# 🔹 Create (C) — Dictionary Declaration
# ------------------------------------------
chai_order = {
    "customer_name": "Abhishek",
    "chai_type": "Ginger Tea",
    "sugar_level": "Medium",
    "price": 25
}
print("Initial Dictionary:", chai_order)
# 👉 Output: {'customer_name': 'Abhishek', 'chai_type': 'Ginger Tea', 'sugar_level': 'Medium', 'price': 25}

# ------------------------------------------
# 🔹 Read (R) — Accessing Data
# ------------------------------------------
print("\nCustomer Name:", chai_order["customer_name"])
# 👉 Output: Abhishek

print("Chai Type (using get):", chai_order.get("chai_type"))
# 👉 Output: Ginger Tea

print("Unavailable Key (using get):", chai_order.get("milk_type", "Not Mentioned"))
# 👉 Output: Not Mentioned

# ------------------------------------------
# 🔹 Update (U) — Adding / Modifying Data
# ------------------------------------------
chai_order["size"] = "Large"
chai_order["price"] = 35
print("\nAfter Update:", chai_order)
# 👉 Output: {'customer_name': 'Abhishek', 'chai_type': 'Ginger Tea', 'sugar_level': 'Medium', 'price': 35, 'size': 'Large'}

# ------------------------------------------
# 🔹 Delete (D) — Removing Data
# ------------------------------------------
del chai_order["sugar_level"]
print("After del():", chai_order)
# 👉 Output: {'customer_name': 'Abhishek', 'chai_type': 'Ginger Tea', 'price': 35, 'size': 'Large'}

popped = chai_order.pop("size")
print(f"Popped item (size): {popped}")
# 👉 Output: Large
print("After pop():", chai_order)
# 👉 Output: {'customer_name': 'Abhishek', 'chai_type': 'Ginger Tea', 'price': 35}

last_removed = chai_order.popitem()
print(f"Popitem removed: {last_removed}")
# 👉 Output: ('price', 35)
print("After popitem():", chai_order)
# 👉 Output: {'customer_name': 'Abhishek', 'chai_type': 'Ginger Tea'}

chai_order.clear()
print("After clear():", chai_order, "\n")
# 👉 Output: {}

# ------------------------------------------
# 🔹 Re-create dictionary for next examples
# ------------------------------------------
chai_order = {
    "customer_name": "Abhishek",
    "chai_type": "Lemon Tea",
    "addons": ["ginger", "mint"],
    "price": 30
}
print("Recreated Dictionary:", chai_order, "\n")
# 👉 Output: {'customer_name': 'Abhishek', 'chai_type': 'Lemon Tea', 'addons': ['ginger', 'mint'], 'price': 30}

# ------------------------------------------
# 🔹 Copy — returns shallow copy
# ------------------------------------------
copy_dict = chai_order.copy()
print("Copy of dictionary:", copy_dict, "\n")
# 👉 Output: {'customer_name': 'Abhishek', 'chai_type': 'Lemon Tea', 'addons': ['ginger', 'mint'], 'price': 30}

# ------------------------------------------
# 🔹 keys(), values(), items()
# ------------------------------------------
print("Keys:", chai_order.keys())
# 👉 Output: dict_keys(['customer_name', 'chai_type', 'addons', 'price'])

print("Values:", chai_order.values())
# 👉 Output: dict_values(['Abhishek', 'Lemon Tea', ['ginger', 'mint'], 30])

print("Items:", chai_order.items(), "\n")
# 👉 Output: dict_items([('customer_name', 'Abhishek'), ('chai_type', 'Lemon Tea'), ('addons', ['ginger', 'mint']), ('price', 30)])

# Iteration
print("🔁 Iterating using for loop:")
for key, value in chai_order.items():
    print(f"{key} ➜ {value}")
# 👉 Output:
# customer_name ➜ Abhishek
# chai_type ➜ Lemon Tea
# addons ➜ ['ginger', 'mint']
# price ➜ 30

# ------------------------------------------
# 🔹 fromkeys()
# ------------------------------------------
keys = ["tea", "coffee", "milk"]
default_menu = dict.fromkeys(keys, "Available")
print("\nMenu using fromkeys():", default_menu)
# 👉 Output: {'tea': 'Available', 'coffee': 'Available', 'milk': 'Available'}

# ------------------------------------------
# 🔹 setdefault()
# ------------------------------------------
print("Setdefault (existing key):", chai_order.setdefault("price", 25))
# 👉 Output: 30
print("Setdefault (new key):", chai_order.setdefault("temperature", "Hot"))
# 👉 Output: Hot
print("After setdefault():", chai_order, "\n")
# 👉 Output: {'customer_name': 'Abhishek', 'chai_type': 'Lemon Tea', 'addons': ['ginger', 'mint'], 'price': 30, 'temperature': 'Hot'}

# ------------------------------------------
# 🔹 update()
# ------------------------------------------
extras = {"served": True, "rating": 4.5}
chai_order.update(extras)
print("After update() with extras:", chai_order, "\n")
# 👉 Output: {'customer_name': 'Abhishek', 'chai_type': 'Lemon Tea', 'addons': ['ginger', 'mint'], 'price': 30, 'temperature': 'Hot', 'served': True, 'rating': 4.5}

# ------------------------------------------
# 🔹 Membership Test
# ------------------------------------------
print("Is 'price' in dictionary?", "price" in chai_order)
# 👉 Output: True
print("Is 'milk_type' not in dictionary?", "milk_type" not in chai_order, "\n")
# 👉 Output: True

# ------------------------------------------
# 🔹 Dictionary Comprehension
# ------------------------------------------
prices = {"ginger": 20, "green": 25, "lemon": 30}
double_prices = {key: value * 2 for key, value in prices.items()}
print("Double Prices (Dict Comprehension):", double_prices, "\n")
# 👉 Output: {'ginger': 40, 'green': 50, 'lemon': 60}

# ------------------------------------------
# 🔹 Nested Dictionary Example
# ------------------------------------------
tea_shop = {
    "shop_name": "Chai Junction",
    "location": "Delhi",
    "menu": {
        "Ginger Tea": {"price": 20, "available": True},
        "Green Tea": {"price": 25, "available": True},
        "Lemon Tea": {"price": 30, "available": False}
    }
}

print("Nested Dictionary Example:\n", tea_shop, "\n")
# 👉 Output:
# {'shop_name': 'Chai Junction', 'location': 'Delhi', 'menu': {'Ginger Tea': {'price': 20, 'available': True}, 'Green Tea': {'price': 25, 'available': True}, 'Lemon Tea': {'price': 30, 'available': False}}}

print("Price of Lemon Tea:", tea_shop["menu"]["Lemon Tea"]["price"])
# 👉 Output: 30

print("Is Green Tea available?", tea_shop["menu"]["Green Tea"]["available"], "\n")
# 👉 Output: True

print("🔁 Iterating through Nested Dictionary:")
for tea_name, details in tea_shop["menu"].items():
    print(f"{tea_name} ➜ Price: {details['price']} | Available: {details['available']}")
# 👉 Output:
# Ginger Tea ➜ Price: 20 | Available: True
# Green Tea ➜ Price: 25 | Available: True
# Lemon Tea ➜ Price: 30 | Available: False

# ------------------------------------------
# 🔹 Merging Two Dictionaries
# ------------------------------------------
dict1 = {"tea": 10, "coffee": 20}
dict2 = {"milk": 15, "coffee": 25}
merged = dict1 | dict2
print("\nMerged Dictionary using | :", merged)
# 👉 Output: {'tea': 10, 'coffee': 25, 'milk': 15}

# ------------------------------------------
# 🔹 Length, Sorting, Min/Max keys
# ------------------------------------------
print("\nLength of dict1:", len(dict1))
# 👉 Output: 2

print("Max key:", max(dict1))
# 👉 Output: tea

print("Min key:", min(dict1))
# 👉 Output: coffee

print("Sorted Keys:", sorted(dict1))
# 👉 Output: ['coffee', 'tea']

print("Sorted by keys:", sorted(dict1.items()))
# 👉 Output: [('coffee', 20), ('tea', 10)]

print("\n===== END OF DICTIONARY DEMO =====")
# 👉 END OUTPUT
