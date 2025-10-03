import os

FILE = "expenses.txt"

def log_expense():
    category = input("Category: ")
    amount = float(input("Amount: ₹"))
    with open(FILE, "a") as f:
        f.write(f"{category},{amount}\n")
    print("✅ Expense logged.")

def show_summary():
    if not os.path.exists(FILE):
        print("No expenses yet.")
        return
    total = 0
    categories = {}
    with open(FILE) as f:
        for line in f:
            cat, amt = line.strip().split(",")
            amt = float(amt)
            total += amt
            categories[cat] = categories.get(cat, 0) + amt
    print(f"\n💰 Total: ₹{total}")
    for cat, amt in categories.items():
        print(f"📌 {cat}: ₹{amt}")

while True:
    choice = input("\n1. Log Expense\n2. Show Summary\n3. Exit\nChoose: ")
    if choice == "1": log_expense()
    elif choice == "2": show_summary()
    else: break