# --- Python Standard Library Imports ---
from contextlib import asynccontextmanager

# --- Third-Party Imports ---
from fastapi import FastAPI
from sqlalchemy import create_engine

# --- Project Imports ---
# CHANGE: Removed the dots from these imports
import models
from database import engine
from auth_router import auth_router


# This function runs when the application starts up.
# It ensures that all the database tables defined in models.py are created.
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Application startup: Creating database tables...")
    models.Base.metadata.create_all(bind=engine)
    yield
    print("Application shutdown.")

# Create the main FastAPI application instance with the lifespan event handler.
app = FastAPI(lifespan=lifespan)

# Include the authentication routes from auth_router.py
app.include_router(auth_router)

# A simple root endpoint to confirm the API is running.
@app.get("/")
def read_root():
    return {"message": "Welcome to the Authentication Service API!"}

