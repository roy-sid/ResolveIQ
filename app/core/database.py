
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Load local environment variables from the project root.
# In deployment, environment variables can be supplied by the platform.
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL environment variable is not configured.")

# SQLAlchemy engine manages database connections and connection pooling.
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

# Creates independent database sessions for application operations.
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False,
)


# Base class for all SQLAlchemy ORM models.
class Base(DeclarativeBase):
    pass


# FastAPI dependency: provides a session and closes it after the request.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
