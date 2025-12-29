import csv
from enum import Enum


class TransactionType(Enum):
    INCOME = "Доход"
    EXPENSE = "Расход"


class Category:
    def __init__(self, name, transaction_type):
        self.name = name
        self.type = transaction_type


class Transaction:
    def __init__(self, amount, category, date, description=""):
        self.amount = amount
        self.category = category
        self.date = date
        self.description = description


class FinanceManager:
    def __init__(self, filename="transactions.csv"):
        self.filename = filename
        self.transactions = []
        self.categories = [
            Category("Зарплата", TransactionType.INCOME),
            Category("Инвестиции", TransactionType.INCOME),
            Category("Продукты", TransactionType.EXPENSE),
            Category("Транспорт", TransactionType.EXPENSE),
            Category("Развлечения", TransactionType.EXPENSE),
        ]
        self.load_from_file()

    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        self.save_to_file()

    def delete_transaction(self, index):
        if 0 <= index < len(self.transactions):
            del self.transactions[index]
            self.save_to_file()

    def get_balance(self):
        income = sum(
            t.amount for t in self.transactions
            if t.category.type == TransactionType.INCOME
        )
        expense = sum(
            t.amount for t in self.transactions
            if t.category.type == TransactionType.EXPENSE
        )
        return income - expense

    def get_category_summary(self):
        summary = {}
        for t in self.transactions:
            name = t.category.name
            if name not in summary:
                summary[name] = 0
            if t.category.type == TransactionType.INCOME:
                summary[name] += t.amount
            else:
                summary[name] -= t.amount
        return summary

    def save_to_file(self):
        with open(self.filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Amount", "Category", "Type", "Date", "Description"])
            for t in self.transactions:
                writer.writerow([
                    t.amount,
                    t.category.name,
                    t.category.type.value,
                    t.date,
                    t.description
                ])

    def load_from_file(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    category = next(
                        (c for c in self.categories if c.name == row["Category"]),
                        None
                    )
                    if category:
                        self.transactions.append(
                            Transaction(
                                float(row["Amount"]),
                                category,
                                row["Date"],
                                row["Description"]
                            )
                        )
        except FileNotFoundError:
            pass
