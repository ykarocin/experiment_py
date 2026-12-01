class Product:
    def __init__(self, name: str, price: float, category: str):
        self._name = name
        self._price = price
        self._category = category

    def get_price(self) -> float:
        return self._price

    def get_category(self) -> str:
        return self._category

    def is_expensive(self) -> bool:
        return self._price > 1000
