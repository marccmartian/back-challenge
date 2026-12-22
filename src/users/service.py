from src.users.repository import UsersRepository
from src.users.entity import User

class UserNotFoundError(Exception):
    pass

class UsersService:

    def __init__(self, repository: UsersRepository) -> None:
        self._repository = repository

    def find_all(self) -> list[User]:
        return self._repository.find_all()

    def find_by_id(self, user_id: int) -> User:
        user = self._repository.find_by_id(user_id)
        if user is None:
            raise UserNotFoundError(f"User with ID {user_id} not found")
        return user

    def find_by_email(self, email: str) -> User | None:
        return self._repository.find_by_email(email)

    def create(self, user_data: dict) -> User:
        return self._repository.create(user_data)

    def update(self, user_id: int, user_data: dict):
        user = self._repository.update(user_id, user_data)
        if user is None:
            raise UserNotFoundError(f"User with ID {user_id} not found")
        return user

    def delete(self, user_id: int) -> None:
        deleted = self._repository.delete(user_id)
        if not deleted:
            raise UserNotFoundError(f"User with ID {user_id} not found")

