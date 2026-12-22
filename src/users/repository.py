from src.users.entity import User

class UsersRepository():

    def __init__(self) -> None:
        self._users: list[User] = []
        self._id_counter = 1

    def find_all(self) -> list[User]:
        return self._users.copy()

    def find_by_id(self, user_id: int) -> User | None:
        return next(
            (user for user in self._users if user.id == user_id),
            None
        )

    def find_by_email(self, email: str) -> User | None:
        return next(
            (user for user in self._users if user.email == email),
            None
        )

    def create(self, user_data: dict) -> User:
        user = User(id=self._id_counter, **user_data)
        self._id_counter += 1
        self._users.append(user)
        return user

    def update(self, user_id: int, user_data: dict) -> User | None:
        current_user = self.find_by_id(user_id)
        if current_user is None:
            return None

        updated_data = current_user.model_dump()
        updated_data.update(user_data)
        updated_user = User(**updated_data)

        index = self._users.index(current_user)
        self._users[index] = updated_user

        return updated_user

    def delete(self, user_id: int) -> bool:
        initial_length = len(self._users)
        self._users = [user for user in self._users if user.id != user_id]
        return initial_length != len(self._users)


# users_repository = UsersRepository()

# def get_users_repository() -> UsersRepository:
#     return users_repository