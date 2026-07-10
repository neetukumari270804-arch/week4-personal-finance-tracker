# file_handler.py

import json
import csv
import os
from expenses import Expense

FILE_NAME = "expenses.json"


class FileHandler:

    @staticmethod
    def save_expenses(expenses):

        data = []

        for expense in expenses:
            data.append(expense.to_dict())

        with open(FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)

    @staticmethod
    def load_expenses():

        expenses = []

        if not os.path.exists(FILE_NAME):
            return expenses

        with open(FILE_NAME, "r") as file:
            data = json.load(file)

        for item in data:

            expense = Expense(
                item["date"],
                item["amount"],
                item["category"],
                item["description"]
            )

            expenses.append(expense)

        return expenses

    @staticmethod
    def export_csv(expenses):

        with open("expenses.csv", "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Date",
                "Amount",
                "Category",
                "Description"
            ])

            for expense in expenses:

                writer.writerow([
                    expense.date,
                    expense.amount,
                    expense.category,
                    expense.description
                ])

        print("\nExpenses exported successfully!")

    @staticmethod
    def create_backup(expenses):

        data = []

        for expense in expenses:
            data.append(expense.to_dict())

        with open("backup_expenses.json", "w") as file:
            json.dump(data, file, indent=4)

        print("Backup created successfully!")

    @staticmethod
    def restore_backup():

        expenses = []

        if not os.path.exists("backup_expenses.json"):
            print("Backup file not found.")
            return expenses

        with open("backup_expenses.json", "r") as file:
            data = json.load(file)

        for item in data:

            expense = Expense(
                item["date"],
                item["amount"],
                item["category"],
                item["description"]
            )

            expenses.append(expense)

        print("Backup restored successfully!")

        return expenses