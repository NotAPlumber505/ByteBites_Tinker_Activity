# ByteBites model overview:
# - Customer: stores a customer's name and past purchase history.
# - Item: stores each food/drink item's name, category, price, and popularity rating.
# - Price: represents monetary values and basic price arithmetic for totals.
# - Collection: manages the full catalog of items and supports category filtering and total-cost calculation.

from __future__ import annotations

from decimal import Decimal
from typing import List, Optional


class Customer:
    """Represents a real user with a name and prior item purchases.

    Note: purchase history is modeled as List[Item] in this four-class design.
    """

    def __init__(self, name: str, purchase_history: Optional[List[Item]] = None) -> None:
        self.name = name
        self.purchase_history: List[Item] = purchase_history if purchase_history is not None else []

    def add_purchase(self, item: Item) -> None:
        """Add one purchased item to this customer's history."""
        self.purchase_history.append(item)

    def get_purchase_history(self) -> List[Item]:
        """Return purchase history.

        Refinement target: return a shallow copy to avoid external mutation.
        """
        return self.purchase_history.copy()


class Item:
    """Represents a sellable menu item in the ByteBites catalog."""

    POPULARITY_MIN = 0.0
    POPULARITY_MAX = 5.0

    def __init__(self, name: str, category: str, price: Price, popularity_rating: float) -> None:
        self.name = name
        self.category = category
        self.price = price
        self.popularity_rating = popularity_rating

    def is_in_category(self, category: str) -> bool:
        """Check whether this item belongs to the provided category.

        Refinement target: define and keep one comparison rule
        (recommended: case-insensitive exact match).
        """
        return self.category.strip().lower() == category.strip().lower()


class Price:
    """Represents monetary value and arithmetic for totals."""

    def __init__(self, amount: Decimal, currency: str) -> None:
        """Initialize money value.

        Refinement target: normalize currency format (e.g., uppercase) and
        enforce non-negative amounts.
        """
        self.amount = amount
        self.currency = currency

    def add(self, other: Price) -> Price:
        """Return a new Price that is the sum of this and other.

        Refinement target: require matching currencies; raise ValueError if not.
        """
        pass

    def multiply(self, quantity: int) -> Price:
        """Return a new Price multiplied by quantity."""
        pass


class Collection:
    """Represents the full catalog of items with category filtering.

    Note: total-cost behavior remains here as a temporary stand-in for a
    future Transaction class.
    """

    def __init__(self, items: Optional[List[Item]] = None) -> None:
        self.items: List[Item] = items if items is not None else []

    def add_item(self, item: Item) -> None:
        """Add one item to the catalog."""
        self.items.append(item)

    def remove_item(self, item_name: str) -> bool:
        """Remove one item by name.

        Refinement target: when duplicates exist, remove the first match.
        """
        pass

    def filter_by_category(self, category: str) -> List[Item]:
        """Return items that match the requested category."""
        pass

    def get_total_cost(self, selected_items: List[Item]) -> Price:
        """Return total cost for selected items using Price arithmetic."""
        pass