from lib.cash_register import CashRegister


def test_register_defaults_and_add_item():
    register = CashRegister()
    assert register.discount == 0
    assert register.total == 0
    assert register.items == []
    assert register.previous_transactions == []

    register.add_item("Notebook", 10, 2)
    assert register.total == 20
    assert register.items == ["Notebook"]
    assert len(register.previous_transactions) == 1


def test_discount_validation_and_apply_discount(capsys):
    register = CashRegister(discount=20)
    assert register.discount == 20

    register.discount = 150
    captured = capsys.readouterr()
    assert "Not valid discount" in captured.out
    assert register.discount == 20

    register.apply_discount()
    captured = capsys.readouterr()
    assert "There is no discount to apply." in captured.out

    register.add_item("Pen", 5, 2)
    register.apply_discount()
    assert register.total == 8
    assert register.previous_transactions == []
    assert register.items == []


def test_void_last_transaction():
    register = CashRegister()
    register.add_item("Book", 15, 1)
    register.add_item("Marker", 5, 2)
    register.void_last_transaction()

    assert register.total == 15
    assert register.items == ["Book"]
    assert len(register.previous_transactions) == 1