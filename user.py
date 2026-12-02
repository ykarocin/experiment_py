import uuid
from typing import Optional


class User:
    def __init__(self, name: str, loyalty_points: int, email: Optional[str]): # current change
        self._id = str(uuid.uuid4())
        self._name = name
        self._loyalty_points = loyalty_points # current change
        self._email = email

    def get_loyalty_points(self) -> int: # current change
        return self._loyalty_points # current change

    def get_email(self) -> Optional[str]:
        return self._email

    def get_id(self) -> str:
        return self._id

    def print_user(self) -> None:
        print(f"User: {self._name} | Loyalty Points: {self._loyalty_points}") # current change
