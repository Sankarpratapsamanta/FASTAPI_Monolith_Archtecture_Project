from sqlalchemy.orm import Session
from app.modules.users.models import User
from app.modules.users.services import UserService


def get_user_by_id(db: Session, user_id: int) -> User | None:
    return UserService.get_by_id(db, user_id)