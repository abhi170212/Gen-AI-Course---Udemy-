

# 1️> Basic Example — Combine Two Lists
print("\n Basic zip() Example:")
chai_types = ["Ginger", "Masala", "Lemon"]
prices = [15, 20, 25]

for chai, price in zip(chai_types, prices):
    print(f"{chai} Chai costs ₹{price}")

# ---------------------------------------------------

# 2️⃣ Converting Zipped Result to List or Dictionary
print("\n2️⃣ Convert Zipped Data to List and Dict:")

zipped_data = zip(chai_types, prices)
print("As List:", list(zip(chai_types, prices)))
print("As Dictionary:", dict(zip(chai_types, prices)))

# ---------------------------------------------------

# 3️⃣ Unzipping (reverse of zip)
print("\n3️⃣ Unzipping Example:")

zipped = zip(chai_types, prices)
chai_list, price_list = zip(*zipped)
print("Chai List:", chai_list)
print("Price List:", price_list)

# ---------------------------------------------------

# 4️⃣ Using zip() with 3 Lists
print("\n4️⃣ Using zip() with 3 Lists:")

ratings = [4.5, 4.8, 4.2]

for chai, price, rating in zip(chai_types, prices, ratings):
    print(f"{chai} Chai - ₹{price} - Rating: {rating}⭐")

# ---------------------------------------------------

# 5️⃣ Handling Unequal Length Lists
print("\n5️⃣ zip() with Unequal Length Lists:")

extra_prices = [10, 20]  # shorter list
for chai, price in zip(chai_types, extra_prices):
    print(f"{chai} Chai - ₹{price}")

print("Note: zip() stops at the shortest list length 🚦")

# ---------------------------------------------------

# 6️⃣ Advanced Example — Chai Shop Billing System
print("\n6️⃣ Advanced: Chai Billing System 🍵")

chai_menu = ["Ginger", "Masala", "Lemon", "Green"]
prices = [15, 20, 25, 30]
quantities = [2, 1, 3, 0]

print("\n🧾 Customer Order Summary:\n")

total_bill = 0

for chai, price, qty in zip(chai_menu, prices, quantities):
    if qty == 0:
        print(f"{chai} Chai - Not ordered ❌")
        continue
    cost = price * qty
    total_bill += cost
    print(f"{chai} Chai × {qty} = ₹{cost}")

print(f"\n💰 Total Bill Amount: ₹{total_bill}")

# ---------------------------------------------------

# 7️⃣ Bonus: zip() with user input
print("\n7️⃣ Bonus Example: User Input with zip()")

names = []
marks = []

n = int(input("Enter number of students: "))
for i in range(n):
    name = input(f"Enter name of student {i+1}: ")
    mark = int(input(f"Enter marks of {name}: "))
    names.append(name)
    marks.append(mark)

print("\n📋 Student Marks Summary:")
for name, mark in zip(names, marks):
    print(f"{name} scored {mark} marks")

# ---------------------------------------------------
print("\n✅ All zip() examples completed successfully!")
