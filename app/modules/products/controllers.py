from sqlalchemy.orm import Session

from app.modules.products.models import Product
from app.modules.products.schemas import ProductCreateSchema, ProductResponseSchema
from app.modules.products.services import ProductService


class ProductNotFoundError(Exception):
    pass

class ProductController:

    @staticmethod
    def create_product(db: Session, product_data: ProductCreateSchema) -> Product:
        return ProductService.create(db, name=product_data.name, description=product_data.description, price=product_data.price)

    @staticmethod
    def get_product_by_id(db: Session, product_id: int) -> Product:
        product = ProductService.get_by_id(db, product_id)
        if not product:
            raise ProductNotFoundError(f"Product with ID '{product_id}' not found.")
        return product
    
    @staticmethod
    def get_all_products(db: Session) -> list[Product]:
        return ProductService.get_all(db)
        