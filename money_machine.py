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
        print("Please insert money.")
        for coin in self.MONEY_VALUES:
            self.money_received += int(input(f"How many {coin}?: ")) * self.MONEY_VALUES[coin]
        return self.money_received

    def make_payment(self, cost):
        self.process_money()
        if self.money_received >= cost:
            change = round(self.money_received - cost, 2)
            print(f"Here is {self.CURRENCY}{change} in change.")
            self.profit += cost
            self.money_received = 0
            return True
        print("Sorry, not enough money. Refunded.")
        self.money_received = 0
        return False