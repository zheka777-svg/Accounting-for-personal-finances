import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from finance_classes import FinanceManager, Transaction


class FinanceApp:
    def __init__(self, root):
        self.manager = FinanceManager()
        self.root = root
        self.root.title("Учет личных финансов")
        self.root.geometry("800x600")
        self.create_ui()

    def create_ui(self):
        input_frame = ttk.LabelFrame(self.root, text="Добавить операцию", padding=10)
        input_frame.pack(fill=tk.X, padx=10, pady=5)

        ttk.Label(input_frame, text="Сумма").grid(row=0, column=0, sticky=tk.W)
        self.amount_entry = ttk.Entry(input_frame)
        self.amount_entry.grid(row=0, column=1)

        ttk.Label(input_frame, text="Категория").grid(row=1, column=0, sticky=tk.W)
        self.category_var = tk.StringVar()
        self.category_box = ttk.Combobox(
            input_frame,
            textvariable=self.category_var,
            values=[c.name for c in self.manager.categories]
        )
        self.category_box.grid(row=1, column=1)

        ttk.Label(input_frame, text="Дата").grid(row=2, column=0, sticky=tk.W)
        self.date_entry = ttk.Entry(input_frame)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.date_entry.grid(row=2, column=1)

        ttk.Label(input_frame, text="Описание").grid(row=3, column=0, sticky=tk.W)
        self.desc_entry = ttk.Entry(input_frame)
        self.desc_entry.grid(row=3, column=1)

        ttk.Button(input_frame, text="Добавить", command=self.add_transaction)\
            .grid(row=4, column=0, pady=5)
        ttk.Button(input_frame, text="Удалить", command=self.delete_transaction)\
            .grid(row=4, column=1, pady=5)
        ttk.Button(input_frame, text="Аналитика", command=self.show_analytics)\
            .grid(row=4, column=2, padx=5)

        self.balance_label = ttk.Label(self.root, font=("Arial", 12, "bold"))
        self.balance_label.pack(pady=5)
        self.update_balance()

        self.tree = ttk.Treeview(
            self.root,
            columns=("date", "category", "type", "amount", "desc"),
            show="headings"
        )
        for col, text in zip(
            self.tree["columns"],
            ["Дата", "Категория", "Тип", "Сумма", "Описание"]
        ):
            self.tree.heading(col, text=text)

        self.tree.pack(fill=tk.BOTH, expand=True)
        self.update_table()

    def add_transaction(self):
        try:
            amount = float(self.amount_entry.get())
            category = next(
                c for c in self.manager.categories
                if c.name == self.category_var.get()
            )
            date = self.date_entry.get()
            desc = self.desc_entry.get()

            self.manager.add_transaction(Transaction(amount, category, date, desc))
            self.update_table()
            self.update_balance()
            self.amount_entry.delete(0, tk.END)
            self.desc_entry.delete(0, tk.END)

        except Exception:
            messagebox.showerror("Ошибка", "Проверьте введенные данные")

    def delete_transaction(self):
        selected = self.tree.selection()
        if selected:
            index = self.tree.index(selected[0])
            self.manager.delete_transaction(index)
            self.update_table()
            self.update_balance()

    def show_analytics(self):
        win = tk.Toplevel(self.root)
        win.title("Аналитика")
        for cat, val in self.manager.get_category_summary().items():
            ttk.Label(win, text=f"{cat}: {val:.2f} руб.").pack(anchor=tk.W, padx=10)

    def update_table(self):
        self.tree.delete(*self.tree.get_children())
        for t in self.manager.transactions:
            self.tree.insert("", tk.END, values=(
                t.date,
                t.category.name,
                t.category.type.value,
                f"{t.amount:.2f}",
                t.description
            ))

    def update_balance(self):
        self.balance_label.config(
            text=f"Баланс: {self.manager.get_balance():.2f} руб."
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = FinanceApp(root)
    root.mainloop()
