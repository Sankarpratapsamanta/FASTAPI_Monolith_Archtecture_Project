from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.users.models import User

class UserService:
    
    @staticmethod
    def create(db: Session, username: str, email: str) -> User:
        new_user = User(username=username, email=email)
        db.add(new_user)
        db.flush()
        return new_user
    
    @staticmethod
    def get_by_id(db: Session, user_id: int) -> User | None:
        return db.get(User, user_id)
    
    @staticmethod
    def get_by_email(db: Session, email: str) -> User | None:
        stmt = select(User).where(User.email == email)
        return db.scalar(stmt)
    
    @staticmethod
    def get_all(db: Session) -> list[User]:
        stmt = select(User).order_by(User.id)
        return db.scalars(stmt).all()