if __package__:
    from .cart import Cart
    from .order_service import OrderService
    from .product import Product
    from .user import User
else:
    from cart import Cart
    from order_service import OrderService
    from product import Product
    from user import User


def main() -> None:
    # Criando usuário
    user = User("Alice", 300, "alice@example.com") # current change

    # Criando produtos
    p1 = Product("Notebook", 1500, 15, "Electronics") # current change
    p2 = Product("Mouse", 50, 0.5, "Electronics") # current change
    p3 = Product("Cadeira", 700, 7, "Furniture") # current change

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
