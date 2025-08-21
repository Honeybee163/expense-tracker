import json

# file to store all expenses
allExpenses = 'storage.json'


# add expense
def add_Expense():
    try:
        amount = int(input('Enter amount: '))
    except ValueError:
        print("❌ Amount must be a number!")
        return

    category = input('Enter category (food, travel, bills, etc.): ')
    date = input('Enter date like (2025-08-20): ')
    description = input('Enter description: ')

    # create a new dictionary each time
    addExpense = {
        'amount': amount,
        'category': category,
        'date': date,
        'description': description
    }

    # load existing expenses (or start with empty list)
    try:
        with open(allExpenses, 'r') as f:
            expenses = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        expenses = []

    # add new expense
    expenses.append(addExpense)

    # save back to file
    with open(allExpenses, 'w') as f:
        json.dump(expenses, f, indent=4)

    print("✅ Expense saved successfully!")


# view all expenses
def view_Expenses():
    try:
        with open(allExpenses, 'r') as f:
            expenses = json.load(f)
            if not expenses:
                print("❌ No expenses found!")
            else:
                print("\n📋 All Expenses:")
                for exp in expenses:
                    print(f"💰 {exp['amount']} | 📂 {exp['category']} | 📅 {exp['date']} | 📝 {exp['description']}")
    except FileNotFoundError:
        print("❌ No expenses file found!")
    except json.JSONDecodeError:
        print("❌ File is empty or corrupted!")


# view by category
def view_by_category():
    try:
        category = input('Enter category: ')
        with open(allExpenses, 'r') as f:
            expenses = json.load(f)

            found = False
            for expense in expenses:
                if expense['category'].lower() == category.lower():
                    print(f"💰 {expense['amount']} | 📅 {expense['date']} | 📝 {expense['description']}")
                    found = True
            
            if not found:
                print("❌ No expenses found in this category.")

    except FileNotFoundError:
        print("❌ No expenses file found!")
    except json.JSONDecodeError:
        print("❌ File is empty or corrupted!")


# view by month
def view_by_month():
    try:
        month = input('Enter month (YYYY-MM): ')
        with open(allExpenses, 'r') as f:
            expenses = json.load(f)

            found = False
            for expense in expenses:
                if expense['date'].startswith(month):
                    print(f"💰 {expense['amount']} | 📂 {expense['category']} | 📝 {expense['description']}")
                    found = True
            
            if not found:
                print("❌ No expenses found in this month.")

    except FileNotFoundError:
        print("❌ No expenses file found!")
    except json.JSONDecodeError:
        print("❌ File is empty or corrupted!")


# total expenses
def total_expenses():
    try:
        with open(allExpenses, 'r') as f:
            expenses = json.load(f)
            total = sum(exp['amount'] for exp in expenses)
            print(f"📊 Total Expense = {total}")
    except FileNotFoundError:
        print("❌ No expenses file found!")
    except json.JSONDecodeError:
        print("❌ File is empty or corrupted!")


def main():
    while True:
        print("\nExpense Tracker")
        print("1 - Add expense")
        print("2 - View all expenses")
        print("3 - Exit")
        print("4 - View by Category")
        print("5 - View by Month")
        print("6 - Total Expense (Summary)")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("❌ Invalid input, enter a number.")
            continue

        if choice == 1:
            add_Expense()
        elif choice == 2:
            view_Expenses()
        elif choice == 3:
            print("👋 Exiting... Goodbye!")
            break
        elif choice == 4:
            view_by_category()
        elif choice == 5:
            view_by_month()
        elif choice == 6:
            total_expenses()
        else:
            print("❌ Invalid choice")


main()
