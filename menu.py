class MenuItem:
    def __init__(self, name, water, milk, coffee, cost):
        self.name = name
        self.cost = cost
        self.ingredients = {
            "water": water,
            "milk": milk,
            "coffee": coffee
        }

class Menu:
    def __init__(self):
        self.menu = [
            MenuItem("Caffe_latte", 60, 480, 14, 300),
            MenuItem("doppio", 60, 0, 16, 200),
            MenuItem("espresso", 30, 0, 8, 150),
            MenuItem("cappuccino", 60, 240, 15, 320)
        ]

    def display_numbered_menu(self):
        for index, item in enumerate(self.menu, start=1):
            print(f"{index}. {item.name} (₹{item.cost})")
            print(f"   - Water: {item.ingredients['water']} ml")
            print(f"   - Milk: {item.ingredients['milk']} ml")
            print(f"   - Coffee: {item.ingredients['coffee']} g\n")

    def get_drink_by_number(self, number):
        if 1 <= number <= len(self.menu):
            return self.menu[number - 1]
        print("Invalid selection.")
        return None