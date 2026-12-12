class CashRegister:
    def __init__(self, discount=0):
        # Initialize register totals, collections, and validated discount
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
        # Reject bool because bool is a subclass of int in Python
        if (
            isinstance(value, int)
            and not isinstance(value, bool)
            and 0 <= value <= 100
        ):
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        line_total = price * quantity
        self.total += line_total
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {
                "item": item,
                "price": price,
                "quantity": quantity,
                "line_total": line_total,
            }
        )

    def apply_discount(self):
        if not self.previous_transactions or self.discount == 0:
            print("There is no discount to apply.")
            return

        # Apply percentage discount to current total
        self.total = self.total * ((100 - self.discount) / 100)

        # Remove the last transaction entry and its matching item entries
        last_tx = self.previous_transactions.pop()
        for _ in range(last_tx["quantity"]):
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

        for _ in range(last_tx["quantity"]):
            if last_tx["item"] in self.items:
                self.items.remove(last_tx["item"])