from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()

is_on = True

while is_on:
    print("\nAvailable drinks:")
    menu.display_numbered_menu()
    choice = input("Enter drink number, or type 'report', 'refill', or 'off': ").strip().lower()

    if choice == 'off':
        is_on = False
    elif choice == 'report':
        coffee_maker.report()
        money_machine.report()
    elif choice == 'refill':
        coffee_maker.resources = {
            "water": 1000,
            "milk": 1000,
            "coffee": 200
        }
        print("Machine refilled.")
    else:
        try:
            selection = int(choice)
            drink = menu.get_drink_by_number(selection)
            if drink and coffee_maker.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
                coffee_maker.make_coffee(drink)
        except ValueError:
            print("Invalid input. Please enter a number or command.")