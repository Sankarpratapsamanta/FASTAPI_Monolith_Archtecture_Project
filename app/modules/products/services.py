from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.products.models import Product

class ProductService:
    
    @staticmethod
    def create(db: Session, name: str, description: str | None, price: Decimal) -> Product:
        new_product = Product(name=name, description=description, price=price)
        db.add(new_product)
        db.flush()
        return new_product
    
    @staticmethod
    def get_by_id(db: Session, product_id: int) -> Product | None:
        return db.get(Product, product_id)
    
    
    @staticmethod
    def get_all(db: Session) -> list[Product]:
        stmt = select(Product).order_by(Product.id)
        return db.scalars(stmt).all()