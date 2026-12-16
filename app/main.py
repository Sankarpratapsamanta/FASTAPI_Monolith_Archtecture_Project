from fastapi import FastAPI

from contextlib import asynccontextmanager

from app.api.router import api_router

from app.core.database import Base, engine

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Mini E-Commerce API", version="1.0.0",lifespan=lifespan)

app.include_router(api_router)


@app.get("/health")
def health_check():
    return {"status": "ok"}
