from .user import User


class DiscountService:
    def apply_discount(self, user: User, total: float) -> float:
        discount = 0.0

        if user.is_premium():
            discount = 0.1

        if total > 500:
            discount += 0.05

        return total * (1 - discount)

    def is_eligible(self, user: User) -> bool:
        return user.is_premium()
