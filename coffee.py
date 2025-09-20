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
            MenuItem(name="Caffe_latte", water=60,milk=480, coffee=14, cost=300),
            MenuItem(name="doppio", water=60,milk=0, coffee=16, cost=200),
            MenuItem(name="espresso", water=30,milk=0, coffee=8, cost=150),
            MenuItem(name="cappuccino", water=60,milk=240, coffee=15, cost=320)
        ]
    def get_items(self):
        options = ""
        for item in self.menu:
            options += f"{item.name}/"
        return options
    
    def display_numbered_menu(self):
        for index,item in enumerate(self.menu,start=1):
            print(f"{index}.{item.name} (₹{item.cost})")
            print(f"  - Water: {item.ingredients['water']} ml")
            print(f"  - Milk: {item.ingredients['milk']} ml")
            print(f"  - Coffee: {item.ingredients['coffee']} g\n")

    def get_drink_by_number(self, number):
        if 1 <= number <= len(self.menu):
            return self.menu[number - 1]
        else:
            print("Invalid selection. Please choose a valid number.")
            return None 
        
menu = Menu()
drinks_name= menu.get_items()
drinks=menu.display_numbered_menu()
number = input(f"Select and enter your drink number {drinks_name}: ")
menu.get_drink_by_number(int(number))

class CoffeeMaker:
    def __init__(self):
        self.resources = {
            "water": 1000,
            "milk": 1000,
            "coffee": 200,
        }

    def report(self):
        print(f"Water: {self.resources['water']}ml")
        print(f"Milk: {self.resources['milk']}ml")
        print(f"Coffee: {self.resources['coffee']}g")

    def is_resource_sufficient(self, drink):
        can_make = True
        for item in drink.ingredients:
            if drink.ingredients[item] > self.resources[item]:
                print(f"Sorry there is not enough {item}.")
                can_make = False
        return can_make

    def make_coffee(self, order):
        for item in order.ingredients:
            self.resources[item] -= order.ingredients[item]
        print(f"Here is your {order.name} ☕️. Enjoy!")
        
        
class MoneyMachine:
    CURRENCY = "₹"
    MONEY_VALUES = {
         "₹100 coins": 100,
         "₹50 coins": 50,
         "₹20 coins": 20,
         "₹10 coins": 10
    }

    def __init__(self):
        self.profit = 0
        self.money_received = 0

    def report(self):
        print(f"Money: {self.CURRENCY}{self.profit}")

    def process_money(self):
        print("Please insert Money.")
        for money in self.MONEY_VALUES:
            self.money_received += int(input(f"How many {money}?: ")) * self.MONEY_VALUES[money]
        return self.money_received

    def make_payment(self, cost):
        self.process_money()
        if self.money_received >= cost:
            change = round(self.money_received - cost, 2)
            print(f"Here is {self.CURRENCY}{change} in change.")
            self.profit += cost
            self.money_received = 0
            return True
        else:
            print("Sorry that's not enough money. Money refunded.")
            self.money_received = 0
            return False

money_machine = MoneyMachine()
coffee_maker = CoffeeMaker()
menu = Menu()

is_on = True

while is_on:
    print("\nAvailable drinks: ")
    menu.display_numbered_menu()
    choice = input(f"Enter serial number of your drink,or type 'report' or 'off': ").strip().lower()
    if choice == 'off':
        is_on = False
    elif choice == 'report':
        coffee_maker.report()
        money_machine.report()
    else:
        selection = int(choice)
        drink = menu.get_drink_by_number(selection)
        if drink and coffee_maker.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
            coffee_maker.make_coffee(drink)
        else:
            print("Please select a valid option.")    