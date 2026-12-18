from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.core.config import settings

# contains database connectivity and SQLAlchemy session management

DATABASE_URL = (
    f"mysql+pymysql://{settings.DB_USER}:"
    f"{settings.DB_PASSWORD}@{settings.DB_HOST}:"
    f"{settings.DB_PORT}/{settings.DB_NAME}"
)

# creates the database engine and session factory
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10,
    echo=False
)


SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


# contains sqlalchemy base and all sqlalchemy models will inherit from this base class
class Base(DeclarativeBase):
    pass

# provides a database session to the application and ensures that the session is closed after use
# it is used as a dependency in FastAPI routes to get a database session for each request
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()