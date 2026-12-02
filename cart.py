from typing import List

if __package__:
    from .product import Product
else:
    from product import Product


class Cart:
    def __init__(self):
        self._products: List[Product] = []

    def add_product(self, p: Product) -> None:
        self._products.append(p)

    def remove_product(self, p: Product) -> None:
        # Java's List.remove(Object) does nothing if the element is absent
        if p in self._products:
            self._products.remove(p)

    def get_products(self) -> List[Product]:
        return self._products

    def get_item_count(self) -> int:
        return len(self._products)

    def calculate_total_with_tax(self) -> float: # current change
        total = 0.0
        for p in self._products:
            total += p.get_price()
        return total
