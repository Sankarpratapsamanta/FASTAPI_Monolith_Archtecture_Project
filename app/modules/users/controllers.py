from sqlalchemy.orm import Session

from app.modules.users.models import User
from app.modules.users.schemas import UserCreateSchema, UserResponseSchema
from app.modules.users.services import UserService


class UserAlreadyExistsError(Exception):
    pass

class UserNotFoundError(Exception):
    pass

class UserController:
    
    @staticmethod
    def create_user(db: Session, user_data: UserCreateSchema) -> User:
        existing_user = UserService.get_by_email(db, user_data.email)
        if existing_user:
            raise UserAlreadyExistsError(f"User with email '{user_data.email}' already exists.")
        new_user = UserService.create(db, username=user_data.username, email=user_data.email)
        return new_user
    
    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> User:
        user = UserService.get_by_id(db, user_id)
        if not user:
            raise UserNotFoundError(f"User with ID '{user_id}' not found.")
        return user
    
    @staticmethod
    def get_all_users(db: Session) -> list[User]:
        return UserService.get_all(db)
        