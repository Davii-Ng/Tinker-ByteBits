from decimal import Decimal
from models import Item, ItemCollection, Customer, Transaction, Staff


def main():
	# Create items and collection
	burger = Item(1, "Spicy Burger", Decimal("8.99"), "Main")
	soda = Item(2, "Large Soda", Decimal("2.50"), "Drinks")
	fries = Item(3, "Fries", Decimal("3.25"), "Sides")

	menu = ItemCollection([burger, soda, fries])

	# Filter by category
	drinks = menu.filter_by_category("Drinks")
	print("Drinks:", drinks)

	# Create customer and transaction
	alice = Customer(1, "Alice", "alice@example.com")
	tx = Transaction(1001, customer=alice)
	tx.add_item(burger)
	tx.add_item(soda)

	# Staff processes transaction
	emp = Staff(10, "Sam", "cashier")
	emp.process_transaction(tx)

	print("Transaction:", tx)
	print("Total:", tx.total_cost())
	print("Customer purchase history:", alice.purchase_history)


if __name__ == "__main__":
	main()

