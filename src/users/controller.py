from fastapi import APIRouter, Depends, HTTPException, status
from typing import Annotated

from src.users.service import UsersService, UserNotFoundError
from src.users.schemas import UserResponse, UserCreate, UserUpdate
from src.users.entity import User
from src.users.dependencies import get_users_service


router = APIRouter(prefix="/users", tags=["users"])

UsersServiceDependency = Annotated[UsersService, Depends(get_users_service)]


@router.get("", response_model=list[UserResponse])
def find_all(service: UsersServiceDependency) -> list[User]:
    return service.find_all()


@router.get("/{user_id}", response_model=UserResponse)
def find_by_id(user_id: int, service: UsersServiceDependency) -> User:
    try:
        return service.find_by_id(user_id)
    except UserNotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error


@router.post("", response_model=UserResponse)
def create(user_data: UserCreate, service: UsersServiceDependency) -> User:
    return service.create(user_data.model_dump())


@router.put("/{user_id}", response_model=UserResponse)
def update(user_id: int, user_data: UserUpdate, service: UsersServiceDependency) -> User:
    try:
        changes = user_data.model_dump(exclude_unset=True)
        return service.update(user_id, changes)
    except UserNotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(user_id: int, service: UsersServiceDependency) -> None:
    try:
        service.delete(user_id)
    except UserNotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error