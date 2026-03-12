from __future__ import annotations
from decimal import Decimal
from datetime import datetime
from typing import List, Optional


class Item:
    def __init__(self, id: int, name: str, price: Decimal, category: str, popularity: int = 0):
        self.id = id
        self.name = name
        self.price = Decimal(price)
        self.category = category
        self.popularity = int(popularity)

    def update_popularity(self, delta: int) -> None:
        self.popularity += int(delta)

    def __repr__(self) -> str:
        return f"Item(id={self.id}, name='{self.name}', price={self.price}, category='{self.category}', popularity={self.popularity})"


class Transaction:
    def __init__(self, id: int, customer: Optional["Customer"] = None):
        self.id = id
        self.customer = customer
        self.items: List[Item] = []
        self.timestamp = datetime.utcnow()
        self.processed_by: Optional[Staff] = None

    def add_item(self, item: Item) -> None:
        self.items.append(item)

    def total_cost(self) -> Decimal:
        return sum((item.price for item in self.items), Decimal("0.00"))

    def __repr__(self) -> str:
        return f"Transaction(id={self.id}, items={self.items}, total={self.total_cost()})"


class Customer:
    def __init__(self, id: int, name: str, email: str):
        self.id = id
        self.name = name
        self.email = email
        self.purchase_history: List[Transaction] = []

    def verify_identity(self) -> bool:
        return bool(self.name and isinstance(self.email, str) and "@" in self.email)

    def add_purchase(self, transaction: Transaction) -> None:
        self.purchase_history.append(transaction)

    def __repr__(self) -> str:
        return f"Customer(id={self.id}, name='{self.name}', email='{self.email}')"


class Staff:
    def __init__(self, id: int, name: str, role: str = "clerk"):
        self.id = id
        self.name = name
        self.role = role
        self.managed_transactions: List[Transaction] = []

    def process_transaction(self, transaction: Transaction) -> bool:
        transaction.processed_by = self
        self.managed_transactions.append(transaction)
        if transaction.customer:
            transaction.customer.add_purchase(transaction)
        # update item popularity
        for item in transaction.items:
            try:
                item.update_popularity(1)
            except Exception:
                pass
        return True

    def __repr__(self) -> str:
        return f"Staff(id={self.id}, name='{self.name}', role='{self.role}')"


class ItemCollection:
    def __init__(self, items: Optional[List[Item]] = None):
        self.items = list(items) if items else []

    def add_item(self, item: Item) -> None:
        self.items.append(item)

    def filter_by_category(self, category: str) -> List[Item]:
        return [it for it in self.items if it.category.lower() == category.lower()]

    def find_by_name(self, name: str) -> Optional[Item]:
        for it in self.items:
            if it.name.lower() == name.lower():
                return it
        return None

    def __repr__(self) -> str:
        return f"ItemCollection(items={self.items})"
