# ==========================================
# 🧩 PYTHON COLLECTIONS MODULE DEMO (By Abhishek)
# Covers: namedtuple, deque, Counter, defaultdict, OrderedDict, ChainMap
# ==========================================

from collections import namedtuple, deque, Counter, defaultdict, OrderedDict, ChainMap

print("\n===== PYTHON COLLECTIONS MODULE DEMO =====\n")

# -------------------------------------------------
# 🔹 1. namedtuple — tuple jaisa hota hai but named fields ke sath
# -------------------------------------------------
print("🔸 namedtuple Example:")

# namedtuple define karna
Chai = namedtuple("Chai", ["name", "price", "type"])
chai1 = Chai(name="Ginger", price=25, type="Hot")

print("Chai Details:", chai1)
# 👉 Output: Chai(name='Ginger', price=25, type='Hot')

print("Access by name:", chai1.name)
# 👉 Output: Ginger

print("Access by index:", chai1[1])
# 👉 Output: 25

# Fields ke names dekhne ke liye
print("Fields:", chai1._fields, "\n")
# 👉 Output: ('name', 'price', 'type')


# -------------------------------------------------
# 🔹 2. deque — double-ended queue (fast append/pop from both sides)
# -------------------------------------------------
print("🔸 deque Example:")

tea_queue = deque(["Ginger", "Lemon", "Green"])
print("Initial Queue:", tea_queue)
# 👉 Output: deque(['Ginger', 'Lemon', 'Green'])

tea_queue.append("Black Tea")        # right end me add
tea_queue.appendleft("Masala Tea")   # left end me add
print("After append & appendleft:", tea_queue)
# 👉 Output: deque(['Masala Tea', 'Ginger', 'Lemon', 'Green', 'Black Tea'])

tea_queue.pop()                      # right se remove
tea_queue.popleft()                  # left se remove
print("After pop & popleft:", tea_queue)
# 👉 Output: deque(['Ginger', 'Lemon', 'Green'])

# Reverse deque
tea_queue.reverse()
print("After reverse:", tea_queue, "\n")
# 👉 Output: deque(['Green', 'Lemon', 'Ginger'])


# -------------------------------------------------
# 🔹 3. Counter — kisi iterable me elements ke occurrences count karta hai
# -------------------------------------------------
print("🔸 Counter Example:")

tea_orders = ["Ginger", "Lemon", "Green", "Ginger", "Green", "Ginger"]
order_count = Counter(tea_orders)

print("Count of each tea:", order_count)
# 👉 Output: Counter({'Ginger': 3, 'Green': 2, 'Lemon': 1})

print("Most common 2 teas:", order_count.most_common(2))
# 👉 Output: [('Ginger', 3), ('Green', 2)]

print("Total items count:", sum(order_count.values()))
# 👉 Output: 6

# Update counts
order_count.update(["Green", "Green", "Black"])
print("After update:", order_count)
# 👉 Output: Counter({'Ginger': 3, 'Green': 4, 'Lemon': 1, 'Black': 1})

# Subtract counts
order_count.subtract({"Ginger": 1})
print("After subtract:", order_count, "\n")
# 👉 Output: Counter({'Green': 4, 'Ginger': 2, 'Lemon': 1, 'Black': 1})


# -------------------------------------------------
# 🔹 4. defaultdict — normal dict jaisa but missing key pe default value deta hai
# -------------------------------------------------
print("🔸 defaultdict Example:")

menu = defaultdict(lambda: "Not Available")
menu["Ginger Tea"] = "Available"
menu["Lemon Tea"] = "Available"

print("Ginger Tea:", menu["Ginger Tea"])
# 👉 Output: Available

print("Green Tea (missing key):", menu["Green Tea"])
# 👉 Output: Not Available

print("Full defaultdict:", dict(menu), "\n")
# 👉 Output: {'Ginger Tea': 'Available', 'Lemon Tea': 'Available', 'Green Tea': 'Not Available'}


# -------------------------------------------------
# 🔹 5. OrderedDict — dict jaisa but insertion order maintain karta hai
# -------------------------------------------------
print("🔸 OrderedDict Example:")

menu_ordered = OrderedDict()
menu_ordered["Ginger"] = 25
menu_ordered["Lemon"] = 30
menu_ordered["Green"] = 35

print("Initial OrderedDict:", menu_ordered)
# 👉 Output: OrderedDict([('Ginger', 25), ('Lemon', 30), ('Green', 35)])

# Move an item to end or start
menu_ordered.move_to_end("Ginger")  # Ginger ko end me le jao
print("After move_to_end('Ginger'):", menu_ordered)
# 👉 Output: OrderedDict([('Lemon', 30), ('Green', 35), ('Ginger', 25)])

menu_ordered.move_to_end("Lemon", last=False)  # Lemon ko start me le jao
print("After move_to_end('Lemon', last=False):", menu_ordered)
# 👉 Output: OrderedDict([('Lemon', 30), ('Green', 35), ('Ginger', 25)])

# Pop item (last)
menu_ordered.popitem()
print("After popitem():", menu_ordered, "\n")
# 👉 Output: OrderedDict([('Lemon', 30), ('Green', 35)])


# -------------------------------------------------
# 🔹 6. ChainMap — multiple dicts ko combine karta hai (read-only view)
# -------------------------------------------------
print("🔸 ChainMap Example:")

defaults = {"theme": "light", "font": "Arial"}
user_settings = {"theme": "dark"}

settings = ChainMap(user_settings, defaults)
print("Combined ChainMap:", settings.maps)
# 👉 Output: [{'theme': 'dark'}, {'theme': 'light', 'font': 'Arial'}]

print("Theme (user override):", settings["theme"])
# 👉 Output: dark

print("Font (from default):", settings["font"])
# 👉 Output: Arial

# New map add karna
new_settings = settings.new_child({"font_size": 14})
print("After adding new child:", new_settings.maps)
# 👉 Output: [{'font_size': 14}, {'theme': 'dark'}, {'theme': 'light', 'font': 'Arial'}]

print("\n===== END OF COLLECTIONS DEMO =====")
