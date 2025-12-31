from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.exceptions import RequestValidationError

from app.database.database import Base, engine
from app.src.routers.posts import router
from app.error_handlers import validation_exception_handler


@asynccontextmanager
async def lifespan(fastapi_app: FastAPI):
    Base.metadata.create_all(engine)
    yield
    # Для тестов
    # Base.metadata.drop_all(engine)


fastapi_app = FastAPI(
    lifespan=lifespan,
    title="Blogging Platform API",
)
fastapi_app.include_router(router=router)
# Adding exception handlers
fastapi_app.add_exception_handler(RequestValidationError, validation_exception_handler)


@fastapi_app.get("/")
async def root():
    return {"msg": "Hello World!"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app="app.main:fastapi_app", reload=True)