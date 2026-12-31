from sqlalchemy.orm import Session
from fastapi import Depends
from src.database.database import get_db
from src.users.repository import UsersRepository
from src.users.service import UsersService


def get_users_repository(db: Session = Depends(get_db)) -> UsersRepository:
    return UsersRepository(db)


def get_users_service(repository: UsersRepository = Depends(get_users_repository)) -> UsersService:
    return UsersService(repository)