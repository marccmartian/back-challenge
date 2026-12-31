from sqlalchemy import select
from sqlalchemy.orm import Session
from src.users.entity import User

class UsersRepository():

    def __init__(self, db: Session) -> None:
        self._db = db

    def find_all(self) -> list[User]:
        statement = select(User)
        return list(self._db.scalars(statement).all())

    def find_by_id(self, user_id: int) -> User | None:
        return self._db.get(User, user_id)
    
    def find_by_email(self, email: str) -> User | None:
        statement = select(User).where(User.email == email)
        return self._db.scalars(statement).first()

    def create(self, user_data: dict) -> User:
        user = User(**user_data)
        self._db.add(user)
        self._db.commit()
        self._db.refresh(user)
        return user

    def update(self, user_id: int, user_data: dict) -> User | None:
        current_user = self.find_by_id(user_id)
        if current_user is None:
            return None

        for field, value in user_data.items():
            setattr(current_user, field, value)

        self._db.commit()
        self._db.refresh(current_user)

        return current_user

    def delete(self, user_id: int) -> bool:
        user = self.find_by_id(user_id)

        if user is None:
            return False

        self._db.delete(user)
        self._db.commit()

        return True
