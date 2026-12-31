"""Day 007: Inventory Management System.

Tutor and Writer: Ignatius
A command-line inventory tool demonstrating classes, validation, and JSON storage.
"""

from dataclasses import asdict, dataclass
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("inventory.json")


@dataclass
class Product:
    """Represent a product in the inventory."""

    sku: str
    name: str
    quantity: int
    price: float
    reorder_level: int = 5


class Inventory:
    """Manage products, stock movements, and persistent storage."""

    def __init__(self, data_file: Path = DATA_FILE):
        self.data_file = Path(data_file)
        self.products: dict[str, Product] = {}
        self.load()

    def add_product(
        self, sku: str, name: str, quantity: int, price: float,
        reorder_level: int = 5
    ) -> Product:
        sku, name = sku.strip(), name.strip()
        if not sku or not name:
            raise ValueError("SKU and product name are required.")
        if sku in self.products:
            raise ValueError("A product with this SKU already exists.")
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be a non-negative whole number.")
        if price < 0:
            raise ValueError("Price cannot be negative.")
        if isinstance(reorder_level, bool) or not isinstance(reorder_level, int) or reorder_level < 0:
            raise ValueError("Reorder level must be a non-negative whole number.")

        product = Product(sku, name, quantity, float(price), reorder_level)
        self.products[sku] = product
        self.save()
        return product

    def _get_product(self, sku: str) -> Product:
        try:
            return self.products[sku.strip()]
        except KeyError:
            raise ValueError("Product not found.") from None

    def search(self, term: str) -> list[Product]:
        term = term.strip().casefold()
        if not term:
            return []
        return [
            product for product in self.products.values()
            if term in product.name.casefold() or term in product.sku.casefold()
        ]

    def restock(self, sku: str, amount: int) -> Product:
        if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
            raise ValueError("Restock amount must be a positive whole number.")
        product = self._get_product(sku)
        product.quantity += amount
        self.save()
        return product

    def sell(self, sku: str, amount: int) -> Product:
        if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
            raise ValueError("Sale amount must be a positive whole number.")
        product = self._get_product(sku)
        if amount > product.quantity:
            raise ValueError("Not enough stock available.")
        product.quantity -= amount
        self.save()
        return product

    def low_stock(self) -> list[Product]:
        return [
            product for product in self.products.values()
            if product.quantity <= product.reorder_level
        ]

    def stock_value(self) -> float:
        return sum(product.quantity * product.price for product in self.products.values())

    def save(self) -> None:
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        data = [asdict(product) for product in self.products.values()]
        self.data_file.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def load(self) -> None:
        if not self.data_file.exists():
            return
        try:
            data = json.loads(self.data_file.read_text(encoding="utf-8"))
            self.products = {
                item["sku"]: Product(**item) for item in data
            }
        except (json.JSONDecodeError, KeyError, TypeError) as error:
            raise ValueError(f"Inventory file is invalid: {error}") from error


def display_products(products: list[Product]) -> None:
    if not products:
        print("No products found.")
        return
    print("\nSKU        PRODUCT                   QTY   PRICE")
    print("-" * 52)
    for product in products:
        print(
            f"{product.sku:<10} {product.name[:24]:<24} "
            f"{product.quantity:>4}  KSh {product.price:>8.2f}"
        )


def run() -> None:
    inventory = Inventory()
    menu = (
        "\n=== INVENTORY MANAGER ===\n"
        "1. Add product\n2. View all products\n3. Search products\n"
        "4. Record a sale\n5. Restock product\n6. Low-stock report\n"
        "7. Show total stock value\n0. Exit"
    )

    while True:
        print(menu)
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                sku = input("SKU: ")
                name = input("Product name: ")
                quantity = int(input("Opening quantity: "))
                price = float(input("Unit price (KSh): "))
                level = int(input("Reorder level [5]: ") or "5")
                inventory.add_product(sku, name, quantity, price, level)
                print("Product added.")
            elif choice == "2":
                display_products(list(inventory.products.values()))
            elif choice == "3":
                display_products(inventory.search(input("Search name or SKU: ")))
            elif choice == "4":
                product = inventory.sell(input("SKU: "), int(input("Quantity sold: ")))
                print(f"Sale recorded. Remaining stock: {product.quantity}")
            elif choice == "5":
                product = inventory.restock(input("SKU: "), int(input("Quantity received: ")))
                print(f"Stock updated. New quantity: {product.quantity}")
            elif choice == "6":
                print("Products at or below their reorder level:")
                display_products(inventory.low_stock())
            elif choice == "7":
                print(f"Total inventory value: KSh {inventory.stock_value():,.2f}")
            elif choice == "0":
                print("Inventory saved. Goodbye!")
                break
            else:
                print("Invalid option. Choose a number from the menu.")
        except (ValueError, OSError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    run()
