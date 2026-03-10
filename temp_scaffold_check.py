from decimal import Decimal

from models import Collection, Customer, Item, Price


def main() -> None:
    burger_price = Price(amount=Decimal("8.99"), currency="USD")
    soda_price = Price(amount=Decimal("2.49"), currency="USD")

    spicy_burger = Item(
        name="Spicy Burger",
        category="Food",
        price=burger_price,
        popularity_rating=4.7,
    )
    large_soda = Item(
        name="Large Soda",
        category="Drinks",
        price=soda_price,
        popularity_rating=4.2,
    )

    customer = Customer(name="Alex")
    customer.add_purchase(spicy_burger)

    catalog = Collection()
    catalog.add_item(spicy_burger)
    catalog.add_item(large_soda)

    print("Customer:", customer.name)
    print("Purchase history count:", len(customer.get_purchase_history()))

    print("Item 1:", spicy_burger.name, spicy_burger.category)
    print("Item 1 price:", spicy_burger.price.amount, spicy_burger.price.currency)
    print("Item 1 in 'food' category:", spicy_burger.is_in_category("food"))

    print("Catalog item count:", len(catalog.items))
    print("Catalog item names:", [item.name for item in catalog.items])


if __name__ == "__main__":
    main()