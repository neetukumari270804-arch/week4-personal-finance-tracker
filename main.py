# main.py

from expenses import ExpenseManager
from file_handler import FileHandler
from reports import ReportManager


class FinanceTracker:

    def __init__(self):

        self.manager = ExpenseManager()
        self.reports = ReportManager()
        self.manager.expenses = FileHandler.load_expenses()
        self.budget = 0

    def show_menu(self):

        print("\n" + "=" * 60)
        print("               PERSONAL FINANCE TRACKER")
        print("=" * 60)
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. Search Expenses")
        print("4. Edit Expense")
        print("5. Delete Expense")
        print("6. Generate Monthly Report")
        print("7. View Category Breakdown")
        print("8. Set/Update Budget")
        print("9. Export Data to CSV")
        print("10. View Statistics")
        print("11. Backup/Restore Data")
        print("0. Exit")

        print("=" * 60)

        return input("Enter your choice (0-11): ")

    def set_budget(self):

        while True:

            try:

                amount = float(input("Enter Monthly Budget: ₹"))

                if amount > 0:
                    self.budget = amount
                    print("Budget updated successfully!")
                    break

                else:
                    print("Budget must be greater than zero.")

            except ValueError:

                print("Please enter a valid amount.")
                
    def run(self):

        while True:

            choice = self.show_menu()

            if choice == "1":

                self.manager.add_expense()
                FileHandler.save_expenses(self.manager.expenses)

            elif choice == "2":

                self.manager.view_expenses()

            elif choice == "3":

                self.manager.search_expense()

            elif choice == "4":

                self.manager.edit_expense()
                FileHandler.save_expenses(self.manager.expenses)

            elif choice == "5":

                self.manager.delete_expense()
                FileHandler.save_expenses(self.manager.expenses)

            elif choice == "6":

                self.reports.monthly_report(
                    self.manager.expenses
                )

            elif choice == "7":

                self.reports.category_breakdown(
                    self.manager.expenses
                )

            elif choice == "8":

                self.set_budget()

                self.reports.budget_status(
                    self.manager.expenses,
                    self.budget
                )

            elif choice == "9":

                FileHandler.export_csv(
                    self.manager.expenses
                )

            elif choice == "10":

                self.reports.statistics(
                    self.manager.expenses
                )

            elif choice == "11":

                print("\n1. Create Backup")
                print("2. Restore Backup")

                option = input("Choose option: ")

                if option == "1":

                    FileHandler.create_backup(
                        self.manager.expenses
                    )

                elif option == "2":

                    self.manager.expenses = FileHandler.restore_backup()

                    FileHandler.save_expenses(
                        self.manager.expenses
                    )

                else:

                    print("Invalid option.")

            elif choice == "0":

                FileHandler.save_expenses(
                    self.manager.expenses
                )

                print("\nThank you for using Personal Finance Tracker!")
                break

            else:

                print("Invalid choice! Please enter 0-11.")
def main():

    tracker = FinanceTracker()
    tracker.run()


if __name__ == "__main__":
    main()