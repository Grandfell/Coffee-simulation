import tkinter as tk
from tkinter import messagebox
from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()

root = tk.Tk()
root.title("Coffee Machine")
root.geometry("400x500")

def handle_order(drink):
    def process_payment():
        try:
            amount = int(entry.get())
            if amount >= drink.cost:
                change = amount - drink.cost
                money_machine.profit += drink.cost
                popup.destroy()
                coffee_maker.make_coffee(drink)
                messagebox.showinfo("Enjoy!", f"Here is your {drink.name} ☕️\nChange: ₹{change}")
            else:
                messagebox.showwarning("Payment Failed", "Not enough money.")
                popup.destroy()
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number.")
            popup.destroy()

    if coffee_maker.is_resource_sufficient(drink):
        popup = tk.Toplevel()
        popup.title("Insert Money")
        tk.Label(popup, text=f"{drink.name} costs ₹{drink.cost}").pack(pady=5)
        tk.Label(popup, text="Enter amount you are paying:").pack()
        entry = tk.Entry(popup)
        entry.pack(pady=5)
        tk.Button(popup, text="Submit", command=process_payment).pack(pady=10)
    else:
        messagebox.showerror("Out of Stock", "Insufficient resources.")

# Create drink buttons
for item in menu.menu:
    btn = tk.Button(root, text=f"{item.name} (₹{item.cost})", width=30,
                    command=lambda i=item: handle_order(i))
    btn.pack(pady=5)

def show_report():
    report = f"Water: {coffee_maker.resources['water']}ml\n" \
             f"Milk: {coffee_maker.resources['milk']}ml\n" \
             f"Coffee: {coffee_maker.resources['coffee']}g\n" \
             f"Money: ₹{money_machine.profit}"
    messagebox.showinfo("Machine Report", report)

def refill_machine():
    coffee_maker.resources = {"water": 1000, "milk": 1000, "coffee": 200}
    messagebox.showinfo("Refilled", "Machine refilled to full capacity.")

# Utility buttons
tk.Button(root, text="Report", command=show_report).pack(pady=10)
tk.Button(root, text="Refill", command=refill_machine).pack(pady=5)
tk.Button(root, text="Exit", command=root.quit).pack(pady=20)

root.mainloop()