# reports.py

class ReportManager:

    def monthly_report(self, expenses):

        print("\n========== MONTHLY REPORT ==========")

        if len(expenses) == 0:
            print("No expenses available.")
            return

        total = 0

        for expense in expenses:
            total += expense.amount

        print(f"Total Expenses : ₹{total:.2f}")
        print(f"Total Records  : {len(expenses)}")

    def category_breakdown(self, expenses):

        print("\n========== CATEGORY BREAKDOWN ==========")

        if len(expenses) == 0:
            print("No expenses available.")
            return

        categories = {}

        for expense in expenses:

            if expense.category in categories:
                categories[expense.category] += expense.amount
            else:
                categories[expense.category] = expense.amount

        for category, amount in categories.items():
            print(f"{category} : ₹{amount:.2f}")

    def statistics(self, expenses):

        print("\n========== STATISTICS ==========")

        if len(expenses) == 0:
            print("No expenses available.")
            return

        amounts = []

        for expense in expenses:
            amounts.append(expense.amount)

        print(f"Highest Expense : ₹{max(amounts):.2f}")
        print(f"Lowest Expense  : ₹{min(amounts):.2f}")
        print(f"Average Expense : ₹{sum(amounts)/len(amounts):.2f}")

    def budget_status(self, expenses, budget):

        print("\n========== BUDGET ==========")

        total = 0

        for expense in expenses:
            total += expense.amount

        print(f"Budget : ₹{budget:.2f}")
        print(f"Spent  : ₹{total:.2f}")

        if total <= budget:
            print(f"Remaining : ₹{budget-total:.2f}")
            print("Status : Within Budget")
        else:
            print(f"Exceeded : ₹{total-budget:.2f}")
            print("Status : Budget Exceeded")