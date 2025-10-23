# -----------------------------------------
#  Basic Example: enumerate() in Python
# -----------------------------------------

chai_flavors = ["Ginger", "Masala", "Lemon", "Green"]

print("Available Chai Flavors:\n")

for index, flavor in enumerate(chai_flavors, start=1):
    print(f"{index}. {flavor}")

# Output:
# 1. Ginger
# 2. Masala
# 3. Lemon
# 4. Green



# -------------------------------------------------
#  Advanced Example: enumerate() with Conditions
# -------------------------------------------------

orders = ["Masala", "Lemon", "Ginger", "Green", "Lemon", "Masala"]

print("🔍 Checking Chai Orders:\n")

for index, chai in enumerate(orders, start=1):
    if chai == "Lemon":
        print(f"Order {index}: 🍋 Lemon Tea (Special Care - Add Honey)")
    elif chai == "Masala":
        print(f"Order {index}: 🌿 Masala Chai (Extra Spices Added)")
    else:
        print(f"Order {index}: {chai} Chai ☕")

# Summary of orders
print("\n📋 Order Summary:")
for index, chai in enumerate(orders, start=1):
    print(f"{index}. {chai}")
