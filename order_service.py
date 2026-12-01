from .cart import Cart
from .discount_service import DiscountService
from .payment_service import PaymentService
from .user import User


class OrderService:
    def __init__(self):
        self._discount_service = DiscountService()
        self._payment_service = PaymentService()

    def checkout(self, user: User, cart: Cart) -> None:
        premium_total = 0.0  # previous change

        # previous change
        for p in cart.get_products():
            if p.get_category() == "Electronics":
                premium_total += p.get_price()

        try:
            final_amount = self._discount_service.apply_discount(user, premium_total)  # previous change
            self._payment_service.process_payment(
                user, self._calculate_total(cart) - (premium_total - final_amount)
            )  # previous change
            self._confirm_order(user, cart, final_amount)
        except Exception as e:
            self._handle_error(e)

    def _calculate_total(self, cart: Cart) -> float:
        total = 0.0
        for p in cart.get_products():
            total += p.get_price()
        return total

    def _confirm_order(self, user: User, cart: Cart, value: float) -> None:
        print(f"Order confirmed for user {user.get_id()}")

    def _handle_error(self, e: Exception) -> None:
        print(f"Checkout error: {e}")
