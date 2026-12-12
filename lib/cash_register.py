class CashRegister:
    def __init__(self, discount=0):
        # Initialize register attributes and validate discount via property setter
        self.total = 0
        self.items = []
        self.previous_transactions = []
        self._discount = 0
        self.discount = discount

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        # Exclude bool because bool is a subclass of int in Python
        if (
            isinstance(value, int)
            and not isinstance(value, bool)
            and 0 <= value <= 100
        ):
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity):
        line_total = price * quantity
        self.total += line_total
        self.items.append(item)
        self.previous_transactions.append(
            {
                "item": item,
                "price": price,
                "quantity": quantity,
                "line_total": line_total,
            }
        )

    def apply_discount(self):
        if not self.previous_transactions:
            print("There is no discount to apply.")
            return

        # Apply percentage discount to current total
        self.total = self.total * ((100 - self.discount) / 100)

        # Remove the last entry from previous_transactions and items as specified
        last_tx = self.previous_transactions.pop()
        if last_tx["item"] in self.items:
            self.items.remove(last_tx["item"])

    def void_last_transaction(self):
        if not self.previous_transactions:
            print("No transactions to void.")
            return

        last_tx = self.previous_transactions.pop()
        line_total = last_tx.get(
            "line_total", last_tx["price"] * last_tx["quantity"]
        )
        self.total -= line_total

        if last_tx["item"] in self.items:
            self.items.remove(last_tx["item"])
