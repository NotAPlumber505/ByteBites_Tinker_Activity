# Draft UML from Copilot

## Copilot Mode Chosen
**Ask mode** (best for generating and refining a first-pass diagram from a requirements doc).

## Prompt Used in Copilot Chat
Using `bytebites_spec.md` as context, generate a UML-style class diagram for exactly these four classes: `Customer`, `Item`, `Price`, and `Collection`.

Requirements to map:
- `Customer`: track customer name and past purchase history.
- `Item`: track item name, price, category, and popularity rating.
- `Collection`: manage a full list of items and allow filtering by category.
- `Price`: represent monetary value used by item pricing and totals.

Please include:
1. Core attributes for each class
2. Key methods each class should expose
3. Relationships with multiplicities
4. A short note on any mismatch between these four classes and the feature request (which mentions a transaction object)

Return the result as a Mermaid `classDiagram` plus a plain-English summary.

## UML-Style Diagram (Draft)
```mermaid
classDiagram
    class Customer {
        +customerId: UUID
        +name: String
        +purchaseHistory: List<Item>
        +addPurchase(item: Item): void
        +getPurchaseHistory(): List<Item>
    }

    class Item {
        +itemId: UUID
        +name: String
        +category: String
        +popularityRating: float
        +price: Price
        +isInCategory(category: String): bool
    }

    class Price {
        +amount: decimal
        +currency: String
        +add(other: Price): Price
        +multiply(quantity: int): Price
    }

    class Collection {
        +items: List<Item>
        +addItem(item: Item): void
        +removeItem(itemId: UUID): bool
        +filterByCategory(category: String): List<Item>
        +getTotalCost(selectedItems: List<Item>): Price
    }

    Customer "1" --> "0..*" Item : purchaseHistory
    Collection "1" o-- "0..*" Item : holds
    Item "1" --> "1" Price : pricedAs
    Collection ..> Price : computes total
```

## One-Sentence Class Meaning
- **Customer**: represents a real user with identity and recorded purchase history.
- **Item**: represents one sellable food/drink product with category, rating, and price.
- **Price**: represents money values and arithmetic operations for totals.
- **Collection**: represents the catalog of available items and category-based filtering.

## Review Against Feature Request
- **Extra classes added?** No; diagram uses only the four candidate classes.
- **Missing attributes?** Core requested attributes are present (`name`, item `price`, `category`, `popularityRating`, customer purchase history).
- **Inconsistency found?** Yes: feature request explicitly mentions a separate **transaction object** that stores selected items and computes total cost, but that class is not in the four-class candidate list.
- **Temporary handling in this draft:** `Collection.getTotalCost(selectedItems)` and `Price` operations cover total-cost behavior, but this is a modeling compromise until a dedicated `Transaction` class is added.

## Suggested Follow-up Prompt
Refine this diagram by adding a fifth class `Transaction` (if allowed), move selected-items and total-cost logic from `Collection` into `Transaction`, and keep `Collection` focused only on catalog management.
