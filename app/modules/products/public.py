from sqlalchemy.orm import Session
from app.modules.products.models import Product
from app.modules.products.services import ProductService        


def get_product_by_id(db: Session, product_id: int) -> Product | None:
    return ProductService.get_by_id(db, product_id)