import tkinter as tk
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Category", "Amount", "Note"])

def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    category = category_entry.get()
    amount = amount_entry.get()
    note = note_entry.get()

    with open(FILE_NAME, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([date, category, amount, note])

    status_label.config(text="Expense Added Successfully ✅")

    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    note_entry.delete(0, tk.END)


root = tk.Tk()
root.title("Expense Tracker App")
root.geometry("350x300")


tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack()

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Label(root, text="Note").pack()
note_entry = tk.Entry(root)
note_entry.pack()

tk.Button(root, text="Add Expense", command=add_expense).pack(pady=10)

status_label = tk.Label(root, text="")
status_label.pack()

root.mainloop()