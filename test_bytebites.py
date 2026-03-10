from decimal import Decimal

import pytest

from models import Collection, Customer, Item, Price


def make_sample_items() -> tuple[Item, Item, Item]:
	burger = Item(
		name="Spicy Burger",
		category="Food",
		price=Price(Decimal("10.00"), "usd"),
		popularity_rating=4.6,
	)
	soda = Item(
		name="Large Soda",
		category="Drinks",
		price=Price(Decimal("5.00"), "USD"),
		popularity_rating=4.2,
	)
	shake = Item(
		name="Vanilla Shake",
		category="Drinks",
		price=Price(Decimal("7.50"), "USD"),
		popularity_rating=4.8,
	)
	return burger, soda, shake


def test_calculate_total_with_multiple_items() -> None:
	burger, soda, _ = make_sample_items()
	collection = Collection([burger, soda])

	total = collection.get_total_cost([burger, soda])

	assert total.amount == Decimal("15.00")
	assert total.currency == "USD"


def test_order_total_is_zero_when_empty() -> None:
	collection = Collection()

	total = collection.get_total_cost([])

	assert total.amount == Decimal("0")
	assert total.currency == "USD"


def test_filter_menu_items_by_category_drinks_only() -> None:
	burger, soda, shake = make_sample_items()
	collection = Collection([burger, soda, shake])

	drinks = collection.filter_by_category("drinks")

	assert [item.name for item in drinks] == ["Large Soda", "Vanilla Shake"]
	assert all(item.category == "Drinks" for item in drinks)


def test_filter_by_category_returns_empty_when_no_match() -> None:
	burger, soda, _ = make_sample_items()
	collection = Collection([burger, soda])

	desserts = collection.filter_by_category("Desserts")

	assert desserts == []


def test_sort_items_by_price_ascending_using_collection_data() -> None:
	burger, soda, shake = make_sample_items()
	collection = Collection([burger, soda, shake])

	sorted_items = sorted(collection.items, key=lambda item: item.price.amount)

	assert [item.name for item in sorted_items] == ["Large Soda", "Vanilla Shake", "Spicy Burger"]


def test_sort_items_by_popularity_descending_using_collection_data() -> None:
	burger, soda, shake = make_sample_items()
	collection = Collection([burger, soda, shake])

	sorted_items = sorted(collection.items, key=lambda item: item.popularity_rating, reverse=True)

	assert [item.name for item in sorted_items] == ["Vanilla Shake", "Spicy Burger", "Large Soda"]


def test_total_raises_error_for_mixed_currencies() -> None:
	usd_item = Item("Burger", "Food", Price(Decimal("8.00"), "USD"), 4.1)
	eur_item = Item("Fries", "Food", Price(Decimal("3.00"), "EUR"), 4.0)
	collection = Collection([usd_item, eur_item])

	with pytest.raises(ValueError, match="different currencies"):
		collection.get_total_cost([usd_item, eur_item])


def test_customer_purchase_history_returns_copy_not_original_list() -> None:
	burger, _, _ = make_sample_items()
	customer = Customer("Alex")
	customer.add_purchase(burger)

	history = customer.get_purchase_history()
	history.clear()

	assert len(customer.get_purchase_history()) == 1
