# database.py -- configures database connectivity and sessions

# from sqlalchemy import create_engine
# from sqlalchemy.orm import DeclarativeBase, sessionmaker

# async imports
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

# tells SQLAlchemy where to connect
# . - current directory
# blog.db - file name
SQLALCHEMY_DATABASE_URL = "sqlite+aiosqlite:///./blog.db"  # "sqlite:///./blog.db"

engine = create_async_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

# session - transaction with db
# each request gets its own session
#'auto' settings set to false - we control when data is committed

# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,  # lazy loading?
)


class Base(DeclarativeBase):
    pass


# context manager?
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
