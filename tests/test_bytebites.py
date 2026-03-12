from decimal import Decimal
from models import Item, Transaction, ItemCollection


def test_order_totals_simple_burger_and_soda():
    t = Transaction(200)
    burger = Item(20, "Burger", Decimal("10.00"), "Food")
    soda = Item(21, "Soda", Decimal("5.00"), "Drink")
    t.add_item(burger)
    t.add_item(soda)
    assert t.total_cost() == Decimal("15.00")


def test_empty_transaction_total_is_zero():
    t = Transaction(201)
    assert t.items == []
    assert t.total_cost() == Decimal("0.00")


def test_filter_menu_items_by_category():
    a = Item(1, "Espresso", Decimal("2.00"), "Drink")
    b = Item(2, "Latte", Decimal("3.50"), "Drink")
    c = Item(3, "Bagel", Decimal("1.50"), "Food")
    col = ItemCollection([a, b, c])

    drinks = col.filter_by_category("drink")
    names = {it.name for it in drinks}
    assert names == {"Espresso", "Latte"}
