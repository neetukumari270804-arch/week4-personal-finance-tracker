from datetime import datetime


class Expense:

    def __init__(self, date, amount, category, description):

        self.date = date
        self.amount = amount
        self.category = category
        self.description = description

    def to_dict(self):

        return {
            "date": self.date,
            "amount": self.amount,
            "category": self.category,
            "description": self.description
        }


class ExpenseManager:

    CATEGORIES = [
        "Food",
        "Transport",
        "Shopping",
        "Bills",
        "Health",
        "Education",
        "Entertainment",
        "Other"
    ]

    def __init__(self):

        self.expenses = []

    def validate_date(self, date):

        try:
            datetime.strptime(date, "%d/%m/%Y")
            return True

        except ValueError:
            return False

    def validate_amount(self, amount):

        try:

            amount = float(amount)

            return amount > 0

        except ValueError:

            return False

    def add_expense(self):

        print("\n===== ADD EXPENSE =====")

        while True:

            date = input("Date (DD/MM/YYYY): ")

            if self.validate_date(date):
                break

            print("Invalid Date!")

        while True:

            amount = input("Amount: ")

            if self.validate_amount(amount):
                amount = float(amount)
                break

            print("Invalid Amount!")

        print("\nCategories")

        for i, category in enumerate(self.CATEGORIES, start=1):
            print(f"{i}. {category}")

        while True:

            choice = input("Choose Category: ")

            if choice.isdigit():

                choice = int(choice)

                if 1 <= choice <= len(self.CATEGORIES):

                    category = self.CATEGORIES[choice - 1]
                    break

            print("Invalid Choice!")

        description = input("Description: ")

        expense = Expense(
            date,
            amount,
            category,
            description
        )

        self.expenses.append(expense)

        print("\nExpense added successfully!")

    def view_expenses(self):

        if len(self.expenses) == 0:

            print("\nNo expenses available.")
            return

        print("\n========== EXPENSES ==========")

        for i, expense in enumerate(self.expenses, start=1):

            print(f"\nExpense {i}")
            print("-" * 30)
            print("Date :", expense.date)
            print("Amount :", expense.amount)
            print("Category :", expense.category)
            print("Description :", expense.description)
    def search_expense(self):

        keyword = input("\nEnter Category: ").lower()

        found = False

        for expense in self.expenses:

            if expense.category.lower() == keyword:

                print("\nExpense Found")
                print("-" * 30)
                print("Date :", expense.date)
                print("Amount :", expense.amount)
                print("Category :", expense.category)
                print("Description :", expense.description)

                found = True

        if not found:
            print("No matching expense found.")

    def edit_expense(self):

        if len(self.expenses) == 0:

            print("No expenses available.")
            return

        self.view_expenses()

        try:

            index = int(input("\nEnter expense number to edit: ")) - 1

            if index < 0 or index >= len(self.expenses):

                print("Invalid expense number.")
                return

            expense = self.expenses[index]

            print("\nLeave blank to keep old value.")

            date = input(f"Date ({expense.date}): ")
            amount = input(f"Amount ({expense.amount}): ")
            category = input(f"Category ({expense.category}): ")
            description = input(f"Description ({expense.description}): ")

            if date:
                expense.date = date

            if amount:
                expense.amount = float(amount)

            if category:
                expense.category = category

            if description:
                expense.description = description

            print("\nExpense updated successfully!")

        except ValueError:

            print("Invalid input.")

    def delete_expense(self):

        if len(self.expenses) == 0:

            print("No expenses available.")
            return

        self.view_expenses()

        try:

            index = int(input("\nEnter expense number to delete: ")) - 1

            if index < 0 or index >= len(self.expenses):

                print("Invalid expense number.")
                return

            self.expenses.pop(index)

            print("\nExpense deleted successfully!")

        except ValueError:

            print("Invalid input.")