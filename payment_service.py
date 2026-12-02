from threading import current_thread

if __package__:
    from .user import User
else:
    from user import User


class PaymentService:
    def process_payment(self, user: User, amount: float) -> None:
        self._validate_user(user)
        self._log_payment(user, amount)
        self._execute(amount)

    def _validate_user(self, user: User) -> None:
        if user.get_email() is None:
            raise RuntimeError("Invalid user")

    def _log_payment(self, user: User, amount: float) -> None:
        print(f"User {user.get_id()} paying {amount}")
        print(f"Payment processed on thread: {current_thread().name}") # current change

    def _execute(self, amount: float) -> None:
        print(f"Payment executed: {amount}")
