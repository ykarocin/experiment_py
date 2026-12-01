from .cart import Cart
from .order_service import OrderService
from .product import Product
from .user import User


def main() -> None:
    # Criando usuário
    user = User("Alice", True, "alice@example.com")

    # Criando produtos
    p1 = Product("Notebook", 1500, "Electronics")
    p2 = Product("Mouse", 50, "Electronics")
    p3 = Product("Cadeira", 700, "Furniture")

    # Montando carrinho
    cart = Cart()
    cart.add_product(p1)
    cart.add_product(p2)
    cart.add_product(p3)

    # Criando serviço de pedidos
    order_service = OrderService()

    # Checkout
    order_service.checkout(user, cart)

    print("Programa finalizado.")


if __name__ == "__main__":
    main()
