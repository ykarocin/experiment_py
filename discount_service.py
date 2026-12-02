if __package__:
    from .user import User
else:
    from user import User


class DiscountService:
    def apply_discount(self, user: User, total: float) -> float:
        discount = 0.0

        if user.get_loyalty_points() > 100 and total > 2000: # current change
            discount += 0.15 # current change

        if total > 500:
            discount += 0.05

        return total * (1 - discount)