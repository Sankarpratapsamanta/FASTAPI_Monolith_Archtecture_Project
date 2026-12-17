from pydantic import BaseModel, Field
from decimal import Decimal

class ProductCreateSchema(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    description: str | None = Field(None)
    price: Decimal = Field(..., ge=0,max_digits=10, decimal_places=2)

class ProductResponseSchema(BaseModel):
    id: int
    name: str
    description: str | None
    price: Decimal