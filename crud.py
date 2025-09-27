# --- Python Standard Library Imports ---
from datetime import datetime, timedelta
import random

# --- Third-Party Imports ---
from sqlalchemy.orm import Session

# --- Project Imports ---
# CHANGE: Removed the dots from these imports
import models
import schemas


# --- User Getter Functions ---

def get_user_by_email(db: Session, email: str):
    """
    Fetches a user from the database by their email address.
    Since emails can be associated with multiple roles, this might return the
    first match found. It's best used when the context doesn't depend on a specific role.
    """
    return db.query(models.User).filter(models.User.email == email).first()


def get_user_by_email_and_role(db: Session, email: str, role: models.Role):
    """
    Fetches a unique user from the database by their email and role.
    This is the primary way to look up a user for login and signup checks.
    """
    return db.query(models.User).filter(
        models.User.email == email,
        models.User.role == role
    ).first()


# --- User Creator Function ---

def create_user(db: Session, user: schemas.UserCreate):
    """
    Creates a new user record in the database.
    This function takes the Pydantic UserCreate schema as input, creates a
    SQLAlchemy User model instance, and commits it to the database.
    """
    db_user = models.User(
        name=user.name,
        email=user.email,
        role=user.role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


# --- OTP and Token Update Functions ---

def generate_otp():
    """Generates a random 6-digit OTP."""
    return str(random.randint(100000, 999999))


def update_user_otp(db: Session, db_user: models.User, otp: str, expiration: datetime):
    """
    Updates a user's OTP and its expiration time in the database.
    It also clears any old auth token to ensure a fresh login.
    """
    db_user.otp = otp
    db_user.otp_expiration_time = expiration
    db_user.auth_token = None  # Clear old token on new login attempt
    db_user.auth_token_expiration_time = None
    db.commit()
    db.refresh(db_user)


def update_user_token(db: Session, db_user: models.User, token: str, expiration: datetime):
    """
    Updates a user's auth token and expiration after successful OTP verification.
    It also clears the OTP fields as they are no longer needed.
    """
    db_user.auth_token = token
    db_user.auth_token_expiration_time = expiration
    db_user.otp = None  # Clear OTP after successful verification
    db_user.otp_expiration_time = None
    db.commit()
    db.refresh(db_user)

