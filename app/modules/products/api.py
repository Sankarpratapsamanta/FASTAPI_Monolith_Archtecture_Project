from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.core.database import get_db
from app.modules.products.controllers import ProductController, ProductNotFoundError
from app.modules.products.schemas import ProductCreateSchema, ProductResponseSchema


router = APIRouter(prefix="/products", tags=["Products"])

@router.post("", response_model=ProductResponseSchema, status_code=status.HTTP_201_CREATED)
def create_product(product_data: ProductCreateSchema, db: Session = Depends(get_db)):
    try:
        new_product = ProductController.create_product(db, product_data)
        db.commit()
        return new_product
    except ProductNotFoundError as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Database integrity error.")
    
    
@router.get("/{product_id}", response_model=ProductResponseSchema)
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    try:
        product = ProductController.get_product_by_id(db, product_id)
        return product
    except ProductNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.get("", response_model=list[ProductResponseSchema])
def get_all_products(db: Session = Depends(get_db)):
    products = ProductController.get_all_products(db)
    return products