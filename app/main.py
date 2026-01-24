from fastapi import FastAPI
from app.routes.user_routes import router as user_router
from app.routes.address_routes import router as address_router
from app.db.db_connection import create_users_collection
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await create_users_collection()
    yield
    # Shutdown


app = FastAPI(
    title="FastAPI MongoDB CRUD API",
    description="""
    A scalable RESTful API built with FastAPI and MongoDB (PyMongo) that provides
    full CRUD (Create, Read, Update, Delete) functionality for managing application data.

    The service is designed with a clean architecture and supports:
    - Asynchronous, high-performance API endpoints
    - MongoDB integration via PyMongo
    - Input validation and serialization using Pydantic models
    - Clear separation of concerns between routes, services, and data access layers
    - Production-ready error handling and logging

    This API serves as a foundation for building data-driven applications where
    flexibility, performance, and schema evolution are key requirements.
    """,
    version="0.1.0",
    lifespan=lifespan
)


app.include_router(user_router)
app.include_router(address_router)
