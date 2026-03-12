# ByteBites Design — Class Diagram

Mermaid class diagram for the core ByteBites classes (`Item`, `Transaction`, `Customer`, `ItemCollection`).

```mermaid
classDiagram
    class Item {
        +int id
        +string name
        +Decimal price
        +string category
        +int popularity
        +update_popularity(delta:int): void
    }

    class Transaction {
        +int id
        +Customer customer
        +List~Item~ items
        +datetime timestamp
        +add_item(item:Item): void
        +total_cost(): Decimal
    }

    class Customer {
        +int id
        +string name
        +string email
        +List~Transaction~ purchase_history
        +verify_identity(): bool
        +add_purchase(transaction:Transaction): void
    }

    class ItemCollection {
        +List~Item~ items
        +add_item(item:Item): void
        +filter_by_category(category:string): List~Item~
        +find_by_name(name:string): Item?
    }

    Transaction "1" o-- "0..*" Item : contains
    Customer "1" o-- "0..*" Transaction : purchase_history
    ItemCollection "1" o-- "0..*" Item : manages
    Transaction --> Customer : customer
```
