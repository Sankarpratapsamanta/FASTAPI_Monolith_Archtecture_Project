from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.core.database import get_db
from app.modules.users.controllers import UserController, UserAlreadyExistsError, UserNotFoundError
from app.modules.users.schemas import UserCreateSchema, UserResponseSchema


router = APIRouter(prefix="/users", tags=["Users"])

@router.post("", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
def create_user(user_data: UserCreateSchema, db: Session = Depends(get_db)):
    try:
        new_user = UserController.create_user(db, user_data)
        db.commit()
        return new_user
    except UserAlreadyExistsError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Database integrity error.")
    
    
@router.get("/{user_id}", response_model=UserResponseSchema)
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    try:
        user = UserController.get_user_by_id(db, user_id)
        return user
    except UserNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    
@router.get("", response_model=list[UserResponseSchema])
def get_all_users(db: Session = Depends(get_db)):
    users = UserController.get_all_users(db)
    return users