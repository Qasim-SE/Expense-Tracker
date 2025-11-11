import csv
import os

FILENAME = "expenses.csv"

# --- Load existing expenses ---
def load_expenses():
    expenses = []
    if os.path.exists(FILENAME):
        with open(FILENAME, mode="r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append({
                    "name": row["name"],
                    "category": row["category"],
                    "amount": float(row["amount"])
                })
    return expenses

# --- Save expenses to file ---
def save_expenses(expenses):
    with open(FILENAME, mode="w", newline="") as file:
        fieldnames = ["name", "category", "amount"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for expense in expenses:
            writer.writerow(expense)

# --- Add a new expense ---
def add_expense(expenses):
    name = input("Enter expense name: ")
    category = input("Enter category: ")
    amount = float(input("Enter amount (Rs): "))
    expenses.append({"name": name, "category": category, "amount": amount})
    save_expenses(expenses)
    print("✅ Expense added successfully!\n")

# --- View all expenses ---
def view_expenses(expenses):
    if not expenses:
        print("⚠️ No expenses found.\n")
        return
    print("\n--- All Expenses ---")
    print("{:<15} {:<15} {:<10}".format("Name", "Category", "Amount (Rs)"))
    print("-" * 40)
    for e in expenses:
        print("{:<15} {:<15} {:<10}".format(e['name'], e['category'], e['amount']))
    print("-" * 40)

# --- Show total spent ---
def total_spent(expenses):
    total = sum(e['amount'] for e in expenses)
    print(f"\n💰 Total spent: Rs.{total}\n")

# --- Main Menu ---
def main():
    expenses = load_expenses()
    while True:
        print("==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Spent")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            total_spent(expenses)
        elif choice == "4":
            print("👋 Goodbye! See you later.")
            break
        else:
            print("❌ Invalid option, try again.\n")

if __name__ == "__main__":
    main()
