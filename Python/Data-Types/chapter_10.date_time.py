# ==========================================
# 🕓 PYTHON DATE & TIME BASICS (By Abhishek)
# Beginner friendly for project use
# ==========================================

from datetime import datetime, date, time, timedelta

print("\n===== DATE & TIME BASICS DEMO =====\n")

# 1️⃣ Current Date & Time
now = datetime.now()
print("Current Date and Time:", now)
# Example Output: 2025-10-22 11:45:30.123456

print("Current Date:", now.date())
# Example Output: 2025-10-22

print("Current Time:", now.time())
# Example Output: 11:45:30.123456

# 2️⃣ Create specific Date/Time
custom_dt = datetime(2025, 12, 25, 10, 30, 0)
print("\nCustom DateTime:", custom_dt)
# Output: 2025-12-25 10:30:00

# 3️⃣ Accessing Date Components
today = date.today()
print("\nToday's Date:", today)
print("Year:", today.year)
print("Month:", today.month)
print("Day:", today.day)
# Output Example:
# Year: 2025
# Month: 10
# Day: 22

# 4️⃣ Date Formatting (strftime)
formatted = now.strftime("%d-%m-%Y %H:%M:%S")
print("\nFormatted DateTime:", formatted)
# Example Output: 22-10-2025 11:45:30

# 5️⃣ Convert String to DateTime (strptime)
date_str = "22-10-2025 11:30:00"
converted_dt = datetime.strptime(date_str, "%d-%m-%Y %H:%M:%S")
print("Converted DateTime from String:", converted_dt)
# Output: 2025-10-22 11:30:00

# 6️⃣ Date Arithmetic (Add/Subtract Days)
future_date = today + timedelta(days=5)
past_date = today - timedelta(days=10)
print("\n5 days later:", future_date)
print("10 days ago:", past_date)
# Output Example:
# 5 days later: 2025-10-27
# 10 days ago: 2025-10-12

# 7️⃣ Difference between two dates
d1 = date(2025, 10, 22)
d2 = date(2025, 11, 5)
diff = d2 - d1
print("\nDifference between", d2, "and", d1, "is:", diff)
print("Total days difference:", diff.days)
# Output: 14 days, 0:00:00
# Total days: 14

# 8️⃣ Weekday Information
print("\nWeekday Number (Monday=0):", today.weekday())
print("Isoweekday Number (Monday=1):", today.isoweekday())
# Example Output:
# Weekday Number: 2  (Wednesday)
# Isoweekday Number: 3

# 9️⃣ Combine Date and Time
t = time(15, 30)
combined_dt = datetime.combine(today, t)
print("\nCombined Date & Time:", combined_dt)
# Output: 2025-10-22 15:30:00

# 10️⃣ ISO Format
print("\nISO Format of now:", now.isoformat())
# Output: 2025-10-22T11:45:30.123456

print("\n===== END OF DATE & TIME BASICS =====")
