from fastapi import FastAPI
from app.api.routes import router
from contextlib import asynccontextmanager

from app.api.routes import router
from app.db import Base, engine

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(
    title="Async Job Processing Service",
    lifespan=lifespan,
)

app.include_router(router)
