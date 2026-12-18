"""Модуль 5 (Делай как в Google, гл. 12-13): Fake-хранилище и тесты по принципу DAMP."""
import unittest
from dataclasses import dataclass

@dataclass
class User:
    user_id: str
    email: str
    is_active: bool = True

class InMemoryUserStoreFake:
    """Fake-реализация репозитория (гл. 13): быстрая, детерминированная, без хрупких моков."""
    def __init__(self):
        self._users: dict[str, User] = {}

    def save(self, user: User) -> None:
        self._users[user.user_id] = user

    def get(self, user_id: str) -> User | None:
        return self._users.get(user_id)

class UserOnboardingService:
    def __init__(self, store: InMemoryUserStoreFake):
        self.store = store

    def register(self, user_id: str, email: str) -> User:
        if self.store.get(user_id) is not None:
            raise ValueError(f"User {user_id} already exists")
        user = User(user_id=user_id, email=email.lower().strip())
        self.store.save(user)
        return user

class TestUserOnboardingDAMP(unittest.TestCase):
    """Тесты в стиле DAMP (гл. 12): каждый тест самодостаточен и явно описывает сценарий."""
    def test_register_new_user_normalizes_email_and_persists(self):
        fake_store = InMemoryUserStoreFake()
        service = UserOnboardingService(fake_store)

        created = service.register("u-101", "  Alice@Example.COM ")

        self.assertEqual(created.email, "alice@example.com")
        self.assertEqual(fake_store.get("u-101"), created)

    def test_register_duplicate_user_raises_error(self):
        fake_store = InMemoryUserStoreFake()
        fake_store.save(User(user_id="u-101", email="alice@example.com"))
        service = UserOnboardingService(fake_store)

        with self.assertRaises(ValueError):
            service.register("u-101", "other@example.com")

if __name__ == "__main__":
    unittest.main(verbosity=2)
