classDiagram
    class Customer {
        +int id
        +string name
        +string email
        +List~Transaction~ purchase_history
        +bool verify_identity()
        +void add_purchase(Transaction t)
    }
    class Item {
        +int id
        +string name
        +Decimal price
        +string category
        +int popularity
        +void update_popularity(int delta)
    }
    class Transaction {
        +int id
        +datetime timestamp
        +List~Item~ items
        +Decimal total_cost()
        +void add_item(Item item)
    }
    class Staff {
        +int id
        +string name
        +string role
        +void process_transaction(Transaction t)
    }

    Customer "1" --> "*" Transaction
    Transaction "*" --> "*" Item
    Staff "0..*" --> "*" Transaction