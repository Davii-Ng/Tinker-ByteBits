import pytest
from decimal import Decimal
from models import Item, Transaction, Customer, Staff, ItemCollection


def test_item_update_popularity():
    it = Item(1, "Cookie", Decimal("1.00"), "snack", popularity=0)
    it.update_popularity(3)
    assert it.popularity == 3
    it.update_popularity(-1)
    assert it.popularity == 2


def test_transaction_add_item_and_total_cost():
    t = Transaction(1)
    a = Item(1, "A", Decimal("1.25"), "food")
    b = Item(2, "B", Decimal("2.75"), "food")
    t.add_item(a)
    t.add_item(b)
    assert t.items == [a, b]
    assert t.total_cost() == Decimal("4.00")


def test_customer_verify_identity_and_add_purchase():
    c = Customer(1, "Alice", "alice@example.com")
    assert c.verify_identity() is True
    bad = Customer(2, "", "no-at-symbol")
    assert bad.verify_identity() is False

    t = Transaction(2, customer=c)
    c.add_purchase(t)
    assert t in c.purchase_history


def test_staff_process_transaction_increases_popularity_and_records_purchase():
    c = Customer(3, "Bob", "bob@example.com")
    a = Item(10, "Latte", Decimal("3.50"), "drink", popularity=0)
    b = Item(11, "Muffin", Decimal("2.00"), "food", popularity=5)
    t = Transaction(3, customer=c)
    t.add_item(a)
    t.add_item(b)

    s = Staff(1, "Eve", role="barista")
    res = s.process_transaction(t)
    assert res is True
    assert t.processed_by is s
    assert t in s.managed_transactions
    assert t in c.purchase_history
    assert a.popularity == 1
    assert b.popularity == 6


def test_itemcollection_filter_by_category_and_find_by_name():
    items = [
        Item(1, "Espresso", Decimal("2.00"), "Drink"),
        Item(2, "Latte", Decimal("3.50"), "drink"),
        Item(3, "Bagel", Decimal("1.50"), "Food"),
    ]
    col = ItemCollection(items)
    drinks = col.filter_by_category("drink")
    assert len(drinks) == 2
    names = {it.name for it in drinks}
    assert names == {"Espresso", "Latte"}

    found = col.find_by_name("latte")
    assert found is not None and found.name == "Latte"
    assert col.find_by_name("nonexistent") is None


def test_decimal_sum_burger_and_soda():
    t = Transaction(100)
    burger = Item(10, "Burger", Decimal("10.00"), "Food")
    soda = Item(11, "Soda", Decimal("5.00"), "Drink")
    t.add_item(burger)
    t.add_item(soda)
    assert t.total_cost() == Decimal("15.00")


def test_empty_transaction_total_is_zero_and_no_crash():
    t = Transaction(101)
    # no items added
    assert t.items == []
    assert t.total_cost() == Decimal("0.00")
