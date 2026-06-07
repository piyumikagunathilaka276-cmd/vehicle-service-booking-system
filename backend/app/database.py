from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")



# Connects the FastAPI backend with the PostgreSQL db
engine = create_engine(DATABASE_URL)


# Database session factory used by API endpoints
SessionLocal = sessionmaker(
    autocommit=False,  # Changes are not automatically committed
    autoflush=False,   # Changes are not automatically flushed before queries
    bind=engine        # Bind this session to the PostgreSQL engine
)


# Base class for all SQLAlchemy models
Base = declarative_base()


# Dependency function to provide a database session to API endpoints
def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()