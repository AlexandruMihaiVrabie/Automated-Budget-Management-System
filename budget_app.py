class Category:

    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def get_balance(self):
        total = 0
        for item in self.ledger:
            total += item["amount"]
        return total

    def transfer(self, amount, category):
        if self.withdraw(amount, f"Transfer to {category.name}"):
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        else:
            return False

    def check_funds(self, amount):
        if self.get_balance() >= amount:
            return True
        return False

    def __str__(self):
        title = f"{self.name.center(30, '*')}\n"
        items = ""

        for item in self.ledger:
            desc = f"{item['description'][:23].ljust(23)}"

            amt = f"{item['amount']:>7.2f}"

            items += f"{desc}{amt}\n"

        output = title + items + "Total: " + str(self.get_balance())
        return output


def create_spend_chart(categories):

    output = "Percentage spent by category\n"

    spent_amounts = []
    for category in categories:
        spent = 0
        for item in category.ledger:
            if item["amount"] < 0:
                spent += abs(item["amount"])
        spent_amounts.append(round(spent, 2))

    total_spent = sum(spent_amounts)

    percentages = []
    for amount in spent_amounts:
        percent = (amount / total_spent) * 100

        percentages.append(int(percent // 10) * 10)

    for i in range(100, -1, -10):
        output += str(i).rjust(3) + "| "
        for percent in percentages:
            if percent >= i:
                output += "o  "
            else:
                output += "   "
        output += "\n"

    output += "    " + "-" * ((len(categories) * 3) + 1) + "\n"

    longest_name_length = max([len(cat.name) for cat in categories])
    for i in range(longest_name_length):
        output += "     "
        for category in categories:
            if i < len(category.name):
                output += category.name[i] + "  "
            else:
                output += "   "

        if i < longest_name_length - 1:
            output += "\n"

    return output
