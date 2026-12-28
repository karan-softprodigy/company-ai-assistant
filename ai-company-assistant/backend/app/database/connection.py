#Now we'll connect FastAPI with PostgreSQL. This file is responsible for creating the database connection and providing a session to the FastAPI application.

from sqlalchemy.ext.asyncio import (create_async_engine, async_sessionmaker, AsyncSession)
from app.core.config import settings

# Create an asynchronous engine for connecting to the database -- Engine manages the connection pool and communicates with PostgreSQL. Think of it as the connection manager between FastAPI and your database.
engine = create_async_engine(settings.DATABASE_URL, echo=True, pool_pre_ping=True)


#create a session maker -- A session is used to perform database CRUD operations. We create a session factory so that different API requests can get their own database sessions.
AsyncSessionLocal = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)


#database dependency -- Whenever an API needs database access, it can request a session using Depends(get_db).The session is automatically closed when the request finishes.
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

