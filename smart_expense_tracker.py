import os
import csv
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import matplotlib.pyplot as plt

# --- Constants ---
DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "expenses.csv")
os.makedirs(DATA_DIR, exist_ok=True)

# --- Helper Functions ---
def is_number(value):
    try:
        float(value)
        return True
    except ValueError:
        return False

def read_expenses():
    expenses = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                expenses.append({
                    'Date': row.get('Date', ''),
                    'Category': row.get('Category', ''),
                    'Amount': row.get('Amount', '0'),
                    'Description': row.get('Description', '')
                })
    return expenses

def write_expense(date, category, amount, description):
    file_exists = os.path.exists(DATA_FILE)
    with open(DATA_FILE, 'a', newline='', encoding='utf-8') as f:
        fieldnames = ['Date', 'Category', 'Amount', 'Description']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            'Date': date,
            'Category': category,
            'Amount': amount,
            'Description': description
        })

def clear_expenses_file():
    with open(DATA_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['Date', 'Category', 'Amount', 'Description'])
        writer.writeheader()

def get_summary(expenses):
    total = 0
    categories = {}
    for e in expenses:
        try:
            amt = float(e['Amount'])
        except ValueError:
            amt = 0
        total += amt
        categories[e['Category']] = categories.get(e['Category'], 0) + amt
    return total, categories

def plot_expenses(expenses):
    if not expenses:
        print("No expenses to plot.")
        return
    _, categories = get_summary(expenses)
    plt.bar(categories.keys(), categories.values(), color='skyblue')
    plt.xlabel('Category')
    plt.ylabel('Total Amount ($)')
    plt.title('Expenses by Category')
    plt.show()

# --- GUI ---
class ExpenseTrackerGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Expense Tracker")
        self.geometry("800x500")
        self.create_widgets()
        self.refresh_table()

    def create_widgets(self):
        # Input fields
        tk.Label(self, text="Date (YYYY-MM-DD)").grid(row=0, column=0, padx=5, pady=5)
        self.date_entry = tk.Entry(self)
        self.date_entry.grid(row=0, column=1, padx=5, pady=5)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

        tk.Label(self, text="Category").grid(row=1, column=0, padx=5, pady=5)
        self.category_entry = tk.Entry(self)
        self.category_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(self, text="Amount").grid(row=2, column=0, padx=5, pady=5)
        self.amount_entry = tk.Entry(self)
        self.amount_entry.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(self, text="Description").grid(row=3, column=0, padx=5, pady=5)
        self.desc_entry = tk.Entry(self)
        self.desc_entry.grid(row=3, column=1, padx=5, pady=5)

        # Buttons
        tk.Button(self, text="Add Expense", command=self.add_expense).grid(row=4, column=0, pady=10)
        tk.Button(self, text="Reset All", command=self.reset_all).grid(row=4, column=1, pady=10)
        tk.Button(self, text="Plot Expenses", command=self.plot_expenses_gui).grid(row=4, column=2, pady=10)
        tk.Button(self, text="View Summary", command=self.view_summary).grid(row=4, column=3, pady=10)

        # Table
        self.tree = ttk.Treeview(self, columns=('Date', 'Category', 'Amount', 'Description'), show='headings')
        for col in ('Date', 'Category', 'Amount', 'Description'):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        self.tree.grid(row=5, column=0, columnspan=4, sticky='nsew', padx=5, pady=5)
        self.grid_rowconfigure(5, weight=1)
        self.grid_columnconfigure(3, weight=1)

    def add_expense(self):
        date = self.date_entry.get().strip()
        category = self.category_entry.get().strip()
        amount = self.amount_entry.get().strip()
        description = self.desc_entry.get().strip()

        if not date or not category or amount == '':
            messagebox.showerror("Error", "Date, Category, and Amount are required!")
            return
        if not is_number(amount):
            messagebox.showerror("Error", "Amount must be numeric (int or float).")
            return

        write_expense(date, category, amount, description)
        self.refresh_table()
        self.clear_fields()
        messagebox.showinfo("Success", "Expense added successfully!")

    def refresh_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for e in read_expenses():
            self.tree.insert('', tk.END, values=(
                e['Date'],
                e['Category'],
                f"${e['Amount']}",
                e['Description']
            ))

    def clear_fields(self):
        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.category_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)

    def reset_all(self):
        if messagebox.askyesno("Confirm Reset", "This will clear all expenses! Continue?"):
            clear_expenses_file()
            self.refresh_table()
            self.clear_fields()

    def plot_expenses_gui(self):
        plot_expenses(read_expenses())

    def view_summary(self):
        expenses = read_expenses()
        total, categories = get_summary(expenses)
        summary_text = f"Total Spent: ${total}\nBreakdown by Category:\n"
        for k, v in categories.items():
            summary_text += f"  {k}: ${v}\n"
        messagebox.showinfo("Expense Summary", summary_text)

# --- CLI ---
def cli_view_expenses():
    expenses = read_expenses()
    if not expenses:
        print("No expenses found.")
        return
    total, categories = get_summary(expenses)
    print(f"{'Date':<12} | {'Category':<15} | {'Amount':<10} | Description")
    print("-"*65)
    for e in expenses:
        print(f"{e['Date']:<12} | {e['Category']:<15} | ${e['Amount']:<9} | {e['Description']}")
    print("-"*65)
    print(f"Total: ${total}")
    print("Breakdown by category:")
    for k, v in categories.items():
        print(f"  {k}: ${v}")

def cli_add_expense():
    date = input("Date (YYYY-MM-DD, default today): ").strip() or datetime.now().strftime("%Y-%m-%d")
    category = input("Category: ").strip()
    while True:
        amount = input("Amount: ").strip()
        if is_number(amount):
            break
        print("Invalid input. Enter numeric value (int or float).")
    description = input("Description: ").strip()
    write_expense(date, category, amount, description)
    print("Expense added successfully!")

def cli_reset_all():
    confirm = input("This will clear all expenses. Are you sure? (yes/no): ").strip().lower()
    if confirm == 'yes':
        clear_expenses_file()
        print("All expenses cleared.")

def cli_plot_expenses():
    plot_expenses(read_expenses())

def cli_view_summary():
    expenses = read_expenses()
    total, categories = get_summary(expenses)
    print(f"Total Spent: ${total}")
    print("Breakdown by Category:")
    for k, v in categories.items():
        print(f"  {k}: ${v}")

def cli_mode():
    while True:
        print("\nOptions:\n1. View Expenses\n2. Add Expense\n3. Reset All\n4. Plot Expenses\n5. View Summary\n6. Exit")
        choice = input("Choose: ").strip()
        if choice == '1':
            cli_view_expenses()
        elif choice == '2':
            cli_add_expense()
        elif choice == '3':
            cli_reset_all()
        elif choice == '4':
            cli_plot_expenses()
        elif choice == '5':
            cli_view_summary()
        elif choice == '6':
            print("Exiting CLI mode.")
            break
        else:
            print("Invalid choice.")

# --- Main ---
if __name__ == "__main__":
    mode = input("Choose mode (gui/cli): ").strip().lower()
    if mode == 'cli':
        cli_mode()
    else:
        try:
            app = ExpenseTrackerGUI()
            app.mainloop()
        except Exception as e:
            print("GUI failed, falling back to CLI mode.")
            print(e)
            cli_mode()
