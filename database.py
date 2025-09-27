# --- Python Standard Library Imports ---
import os

# --- Third-Party Imports ---
from dotenv import load_dotenv  # <-- ADD THIS LINE
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# --- Load Environment Variables ---
load_dotenv()  # <-- ADD THIS LINE to load variables from .env

# --- Database Configuration ---
# Get the database URL from the environment variables.
DATABASE_URL = os.getenv("DATABASE_URL")

# Create the SQLAlchemy engine, which is the starting point for any SQLAlchemy application.
# It's the "home base" for the database.
engine = create_engine(DATABASE_URL)

# SessionLocal is a factory for creating new database sessions.
# Each instance of SessionLocal will be a database session.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base is a class that our ORM models will inherit from.
# It connects the model definitions to our database engine.
Base = declarative_base()


# --- Dependency for API Endpoints ---
def get_db():
    """
    This function is a dependency that provides a database session to the API endpoints.
    It ensures that the database session is always closed after the request is finished.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



