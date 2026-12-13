
import csv
import os
from datetime import datetime

# CSV file to store expense records
FILE_NAME = "expenses.csv"

# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "ID", "Date", "Category",
                "Description", "Amount"
            ])

# Add a new expense
def add_expense():
    print("\n--- ADD EXPENSE ---")

    category = input("Enter category (Food/Travel/Shopping): ").strip()
    description = input("Enter description: ").strip()

    if not category or not description:
        print("Category and description cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    expense_id = str(int(datetime.now().timestamp() * 1000000))
    date = datetime.now().strftime("%d-%m-%Y")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            expense_id, date, category,
            description, amount
        ])

    print("Expense added successfully!")

# View all expenses
def view_expenses():
    print("\n--- ALL EXPENSES ---")

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        expenses = list(reader)

    if not expenses:
        print("No expenses recorded yet.")
        return

    print("-" * 75)
    print(f"{'ID':<18} {'Date':<12} {'Category':<12} "
          f"{'Description':<15} {'Amount':>10}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['ID']:<18} "
            f"{expense['Date']:<12} "
            f"{expense['Category']:<12} "
            f"{expense['Description']:<15} "
            f"{float(expense['Amount']):>10.2f}"
        )

    print("-" * 75)

# Calculate total expenses
def total_expenses():
    total = 0

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            total += float(expense["Amount"])

    print(f"\nTotal Expenses: Rs. {total:.2f}")

# Display expenses by category
def category_summary():
    summary = {}

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            category = expense["Category"]
            amount = float(expense["Amount"])

            summary[category] = summary.get(category, 0) + amount

    print("\n--- CATEGORY SUMMARY ---")

    if not summary:
        print("No expenses recorded yet.")
        return

    for category, amount in summary.items():
        print(f"{category}: Rs. {amount:.2f}")

# Delete an expense using its ID
def delete_expense():
    view_expenses()

    expense_id = input("\nEnter the ID to delete: ").strip()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        expenses = list(reader)

    updated_expenses = [
        expense for expense in expenses
        if expense["ID"] != expense_id
    ]

    if len(updated_expenses) == len(expenses):
        print("Expense ID not found!")
        return

    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = [
            "ID", "Date", "Category",
            "Description", "Amount"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(updated_expenses)

    print("Expense deleted successfully!")

# Main application menu
def main():
    create_file()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Category Summary")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")

# Start the application
if __name__ == "__main__":
    main()
