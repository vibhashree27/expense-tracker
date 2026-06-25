# main.py
import json
import os

FILE = "expenses.json"

def load():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return json.load(f)

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

def add_expense(name, amount):
    data = load()
    data.append({"name": name, "amount": float(amount)})
    save(data)
    print(f"Added: {name} ₹{amount}")

def list_expenses():
    data = load()
    if not data:
        print("No expenses yet.")
        return
    for i, e in enumerate(data, 1):
        print(f"{i}. {e['name']} — ₹{e['amount']}")
    total = sum(e['amount'] for e in data)
    print(f"\nTotal: ₹{total}")

def delete_expense(number):
    data = load()
    if number < 1 or number > len(data):
        print("Invalid number.")
        return
    removed = data.pop(number - 1)
    save(data)
    print(f"Deleted: {removed['name']}")

# Simple menu
while True:
    print("\n1. Add  2. List  3. Delete  4. Exit")
    choice = input("Choose: ")
    if choice == "1":
        n = input("Name: ")
        a = input("Amount: ")
        add_expense(n, a)
    elif choice == "2":
        list_expenses()
    elif choice == "3":
        list_expenses()
        n = input("Enter number to delete: ")
        delete_expense(int(n))
    elif choice == "4":
        break