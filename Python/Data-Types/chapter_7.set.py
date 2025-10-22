essentials_tech ={"git","docker","kubernetes","aws","figma"} 
optional_tech = {"figma","adobe xd","MongoDB"}

all_tech = essentials_tech | optional_tech 
print(f"All techs are {all_tech}")

common_tech = essentials_tech & optional_tech
print(f"common tech are {common_tech}")

only_essentials_tech = essentials_tech - common_tech
print(f"Only essentials are {only_essentials_tech}")

print(f"is 'docker' and essentials one? {'docker' in essentials_tech}")



###########################################################


print("\n===== PYTHON SET METHODS DEMO =====\n")

# ------------------------------------------
# 🔹 Basic Set Declaration
# ------------------------------------------
essentials_tech = {"git", "docker", "kubernetes", "aws", "figma"}
optional_tech = {"figma", "adobe xd", "MongoDB"}

print(f"Essentials Tech: {essentials_tech}")
print(f"Optional Tech: {optional_tech}\n")

# ------------------------------------------
# 🔹 add() – ek element add karta hai
# ------------------------------------------
essentials_tech.add("terraform")
print(f"After add(): {essentials_tech}")

# ------------------------------------------
# 🔹 update() – multiple elements ek sath add karta hai
# ------------------------------------------
essentials_tech.update(["python", "react"])
print(f"After update(): {essentials_tech}\n")

# ------------------------------------------
# 🔹 remove() – element delete karta hai (agar na ho to error deta hai)
# ------------------------------------------
essentials_tech.remove("docker")
print(f"After remove('docker'): {essentials_tech}")

# ------------------------------------------
# 🔹 discard() – element delete karta hai (agar na ho to error nahi deta)
# ------------------------------------------
essentials_tech.discard("not_present")  # koi error nahi aayega
print(f"After discard('not_present'): {essentials_tech}\n")

# ------------------------------------------
# 🔹 pop() – random element remove karta hai
# ------------------------------------------
removed = essentials_tech.pop()
print(f"Removed random element using pop(): {removed}")
print(f"After pop(): {essentials_tech}\n")

# ------------------------------------------
# 🔹 clear() – saare elements hata deta hai
# ------------------------------------------
temp = {"a", "b", "c"}
temp.clear()
print(f"After clear(): {temp}\n")

# ------------------------------------------
# 🔹 union() ( | ) – dono sets ko combine karta hai
# ------------------------------------------
all_tech = essentials_tech.union(optional_tech)
print(f"Union (all tech): {all_tech}")

# Shortcut operator
print(f"Union using | : {essentials_tech | optional_tech}\n")

# ------------------------------------------
# 🔹 intersection() ( & ) – common elements dikhata hai
# ------------------------------------------
common_tech = essentials_tech.intersection(optional_tech)
print(f"Intersection (common tech): {common_tech}")

# Shortcut operator
print(f"Intersection using &: {essentials_tech & optional_tech}\n")

# ------------------------------------------
# 🔹 difference() ( - ) – jo pehle set me hain, dusre me nahi
# ------------------------------------------
only_essentials = essentials_tech.difference(optional_tech)
print(f"Difference (only essentials): {only_essentials}")

# Shortcut operator
print(f"Difference using - : {essentials_tech - optional_tech}\n")

# ------------------------------------------
# 🔹 symmetric_difference() ( ^ ) – dono sets ke unique elements
# ------------------------------------------
unique_tech = essentials_tech.symmetric_difference(optional_tech)
print(f"Symmetric Difference: {unique_tech}")

# Shortcut operator
print(f"Symmetric Difference using ^ : {essentials_tech ^ optional_tech}\n")

# ------------------------------------------
# 🔹 issubset() – check karta hai kya ek set dusre me included hai
# ------------------------------------------
small = {"git", "aws"}
print(f"Is small subset of essentials? {small.issubset(essentials_tech)}\n")

# ------------------------------------------
# 🔹 issuperset() – check karta hai kya ek set dusre ko contain karta hai
# ------------------------------------------
print(f"Is essentials superset of small? {essentials_tech.issuperset(small)}\n")

# ------------------------------------------
# 🔹 isdisjoint() – check karta hai kya dono sets me koi common element nahi hai
# ------------------------------------------
frontend = {"react", "vue"}
backend = {"django", "flask"}
print(f"Are frontend and backend disjoint? {frontend.isdisjoint(backend)}\n")

# ------------------------------------------
# 🔹 Built-in functions (len, max, min, sum, sorted)
# ------------------------------------------
numbers = {5, 2, 9, 1, 7}
print(f"Numbers: {numbers}")
print(f"Length: {len(numbers)}")
print(f"Max value: {max(numbers)}")
print(f"Min value: {min(numbers)}")
print(f"Sum: {sum(numbers)}")
print(f"Sorted list: {sorted(numbers)}\n")

# ------------------------------------------
# 🔹 Set Comprehension – ek hi line me set banana
# ------------------------------------------
squares = {x**2 for x in range(1, 6)}
print(f"Set Comprehension (Squares): {squares}\n")

# ------------------------------------------
# 🔹 Membership check
# ------------------------------------------
print(f"Is 'git' in essentials? {'git' in essentials_tech}")
print(f"Is 'docker' not in essentials? {'docker' not in essentials_tech}\n")

print("===== END OF SET DEMO =====")
