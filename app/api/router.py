from fastapi import APIRouter

from app.modules.users.api import router as users_router
from app.modules.products.api import router as products_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(users_router)
api_router.include_router(products_router)