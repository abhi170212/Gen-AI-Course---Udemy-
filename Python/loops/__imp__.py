# ---------------------------------------------------
# 🔁 Loop Control Statements in Python
# break, continue, and loop-else (Programming Tools & Languages)
# ---------------------------------------------------

print("\n🔹 1️⃣ Basic Example: break statement")

for tool in range(1, 6):
    if tool == 4:
        print("Tool 4 is deprecated — stopping loop! 🛑")
        break
    print(f"Checking programming tool {tool}")

print("Loop ended with break.\n")

# ---------------------------------------------------

print("🔹 2️⃣ Basic Example: continue statement")

languages = ["Python", "Java", "C++", "Rust", "PHP"]

for lang in languages:
    if lang == "Rust":
        print("Rust is currently unstable, skipping it 🚫")
        continue
    print(f"Learning {lang} programming language 💻")

print("Loop ended with continue.\n")

# ---------------------------------------------------

print("🔹 3️⃣ Loop fallback (for-else)")

# else executes ONLY if loop completes without break
for lang in ["Python", "JavaScript", "Go"]:
    print(f"Practicing {lang} 💻")
else:
    print("✅ All languages practiced successfully!\n")

# ---------------------------------------------------

print("🔹 4️⃣ Combining break + continue + else (Advanced Example)\n")

tools = ["Git", "Docker", "VSCode", "Eclipse", "ObsoleteTool", "IntelliJ"]

for tool in tools:
    if tool == "ObsoleteTool":
        print(f"{tool} is outdated — stopping tool check immediately! ❌")
        break
    elif tool == "Eclipse":
        print(f"{tool} setup failed, skipping this tool 🚫")
        continue
    print(f"Configuring {tool} tool 🔧")
else:
    # This runs only if no 'break' occurs
    print("\n✅ All tools configured successfully!\n")

print("\nLoop processing finished!\n")

# ---------------------------------------------------

print("🔹 5️⃣ Practical Example: Searching with loop-else")

prog_tools = ["Git", "Python", "Docker", "VSCode", "Java"]
search_item = input("Enter the programming tool/language to search: ").title()

for tool in prog_tools:
    if tool == search_item:
        print(f"{search_item} is available ✅")
        break
else:
    print(f"{search_item} is not found ❌")

print("\nAll loop control examples completed successfully! 🎉")
