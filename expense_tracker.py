# Expense tracker.py

expenses = []   # to store expenses
next_id = 1     # auto-increment ID


def add_expense():
    global next_id
    print("\n--- Add New Expense ---")

    try:
        amount = float(input("Enter amount (₹): "))
    except ValueError:
        print("Invalid amount!")
        return

    category = input("Enter category (Food / Travel / Shopping): ")
    note = input("Enter note: ")

    expense = {
        "id": next_id,
        "amount": amount,
        "category": category,
        "note": note
    }

    expenses.append(expense)
    print(f"Expense added with ID {next_id}")
    next_id += 1


def view_expenses():
    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n--- All Expenses ---")
    for e in expenses:
        print(f"ID:{e['id']} | ₹{e['amount']} | {e['category']} | {e['note']}")


def summary():
    if not expenses:
        print("\nNo expenses to summarize.")
        return

    total = 0
    category_total = {}

    for e in expenses:
        total += e["amount"]
        cat = e["category"]
        category_total[cat] = category_total.get(cat, 0) + e["amount"]

    print("\n--- Expense Summary ---")
    print("Total Expense: ₹", total)
    print("Category Wise:")
    for cat, amt in category_total.items():
        print(f"{cat}: ₹{amt}")


def delete_expense():
    if not expenses:
        print("\nNo expenses to delete.")
        return

    try:
        exp_id = int(input("Enter Expense ID to delete: "))
    except ValueError:
        print("Invalid ID")
        return

    for e in expenses:
        if e["id"] == exp_id:
            expenses.remove(e)
            print("Expense deleted.")
            return

    print("Expense ID not found.")


def menu():
    print("\n==============================")
    print("   Console Expense Tracker")
    print("==============================")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Summary")
    print("4. Delete Expense")
    print("5. Exit")


def main():
    while True:
        menu()
        choice = input("Enter choice (1-5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            summary()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            print("Exiting... Thank you!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
