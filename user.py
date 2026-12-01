import uuid
from typing import Optional


class User:
    def __init__(self, name: str, premium: bool, email: Optional[str]):
        self._id = str(uuid.uuid4())
        self._name = name
        self._premium = premium
        self._email = email

    def is_premium(self) -> bool:
        return self._premium

    def get_email(self) -> Optional[str]:
        return self._email

    def get_id(self) -> str:
        return self._id

    def print_user(self) -> None:
        print(f"User: {self._name} | Premium: {'true' if self._premium else 'false'}")
