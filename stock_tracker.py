import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

# sample stock prices
prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320,
    "AMZN": 130
}

portfolio = {}


def add_stock():
    name = stock_entry.get().upper()
    qty = qty_entry.get()

    if name not in prices:
        messagebox.showerror("Error", "Stock not found")
        return

    try:
        qty = int(qty)
    except:
        messagebox.showerror("Error", "Enter valid quantity")
        return

    portfolio[name] = portfolio.get(name, 0) + qty
    update_display()


def update_display():
    text.delete(1.0, tk.END)
    total = 0

    for stock, qty in portfolio.items():
        value = prices[stock] * qty
        total += value
        text.insert(tk.END, f"{stock} — {qty} shares → ${value}\n")

    text.insert(tk.END, f"\nTotal Investment 💰: ${total}")


def show_chart():
    labels = list(portfolio.keys())
    values = [prices[s]*q for s, q in portfolio.items()]

    if not labels:
        return

    plt.figure()
    plt.pie(values, labels=labels, autopct="%1.1f%%")
    plt.title("Portfolio Distribution")
    plt.show()


# UI
root = tk.Tk()
root.title("Premium Stock Tracker - Harini")
root.geometry("420x500")
root.configure(bg="#121212")

tk.Label(root, text="📊 Stock Tracker", font=("Segoe UI", 20, "bold"),
         bg="#121212", fg="#6c63ff").pack(pady=10)

stock_entry = tk.Entry(root)
stock_entry.pack(pady=5)
stock_entry.insert(0, "Stock name (AAPL)")

qty_entry = tk.Entry(root)
qty_entry.pack(pady=5)
qty_entry.insert(0, "Quantity")

tk.Button(root, text="Add Stock", bg="#6c63ff", fg="white",
          command=add_stock).pack(pady=5)

tk.Button(root, text="Show Chart 📈", bg="#ff4081", fg="white",
          command=show_chart).pack(pady=5)

text = tk.Text(root, height=15)
text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

root.mainloop()
