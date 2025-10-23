
print("Welcome to Python Chai Order Machine 🫖")

chai_menu = ["Ginger", "Masala", "Lemon", "Green"]
print("\nToday's Menu:")
for chai in chai_menu:
    print("-", chai)

order_count = int(input("\nHow many cups would you like? "))

for i in range(1, order_count + 1):
    print(f"Preparing cup {i}... ☕")

print("All orders ready! Enjoy your chai 😋")




for cup in range(1, 6):
    if cup == 3:
        print("Machine cleaning... skipping cup 3 🧽")
        continue
    if cup == 5:
        print("Out of cups! Stopping now 🚫")
        break
    print("Serving Chai Cup", cup)

print("Thank you for visiting! 🙏")
