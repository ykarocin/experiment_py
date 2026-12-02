class Product:
    def __init__(self, name: str, price: float, tax: float, category: str): # curent change
        self._name = name
        self._price = price
        self._tax = tax # current changes
        self._category = category

    def get_price(self) -> float:
        return self._price + self._tax # current change

    def get_category(self) -> str:
        return self._category

    def is_expensive(self) -> bool:
        return self._price > 1000
