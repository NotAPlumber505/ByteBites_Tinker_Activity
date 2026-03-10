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
        normalized_amount = Decimal(amount)
        normalized_currency = currency.strip().upper()

        if normalized_amount < Decimal("0"):
            raise ValueError("Price amount cannot be negative.")
        if not normalized_currency:
            raise ValueError("Currency cannot be empty.")

        self.amount = normalized_amount
        self.currency = normalized_currency

    def add(self, other: Price) -> Price:
        """Return a new Price that is the sum of this and other.

        Refinement target: require matching currencies; raise ValueError if not.
        """
        if self.currency != other.currency:
            raise ValueError("Cannot add prices with different currencies.")
        return Price(amount=self.amount + other.amount, currency=self.currency)

    def multiply(self, quantity: int) -> Price:
        """Return a new Price multiplied by quantity."""
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        return Price(amount=self.amount * Decimal(quantity), currency=self.currency)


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
        target_name = item_name.strip().lower()
        for index, item in enumerate(self.items):
            if item.name.strip().lower() == target_name:
                del self.items[index]
                return True
        return False

    def filter_by_category(self, category: str) -> List[Item]:
        """Return items that match the requested category."""
        return [item for item in self.items if item.is_in_category(category)]

    def get_total_cost(self, selected_items: List[Item]) -> Price:
        """Return total cost for selected items using Price arithmetic."""
        if not selected_items:
            return Price(amount=Decimal("0"), currency="USD")

        total = Price(amount=Decimal("0"), currency=selected_items[0].price.currency)
        for item in selected_items:
            total = total.add(item.price)

        return total