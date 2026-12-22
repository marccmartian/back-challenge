from src.users.repository import UsersRepository
from src.users.service import UsersService


users_repository = UsersRepository()

def get_users_service() -> UsersService:
    return UsersService(users_repository)