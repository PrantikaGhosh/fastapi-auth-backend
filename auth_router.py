# --- Python Standard Library Imports ---
from datetime import datetime, timedelta
import uuid

# --- Third-Party Imports ---
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

# --- Project Imports ---
import crud
import models
import schemas
from database import get_db
from email_service import send_otp_email

# Create an API router
auth_router = APIRouter()


# --- Signup Endpoint ---
@auth_router.post("/signup", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """
    Handles new user registration.
    - Checks if a user with the same email and role already exists.
    - If not, it creates a new user in the database.
    """
    db_user = crud.get_user_by_email_and_role(db, email=user.email, role=user.role)
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An account with this email already exists for the specified role. Please log in."
        )
    return crud.create_user(db=db, user=user)


# --- Login Endpoint ---
@auth_router.post("/login")
def login_for_otp(user_login: schemas.UserLogin, db: Session = Depends(get_db)):
    """
    Handles the first step of user login.
    - Finds the user by email and role.
    - Generates a 6-digit OTP.
    - Saves the OTP and its expiration time (5 minutes) to the database.
    - Sends the OTP to the user's email address.
    """
    db_user = crud.get_user_by_email_and_role(db, email=user_login.email, role=user_login.role)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User with this email and role not found. Please sign up first."
        )

    otp = crud.generate_otp()
    expiration_time = datetime.utcnow() + timedelta(minutes=5)
    crud.update_user_otp(db, db_user=db_user, otp=otp, expiration=expiration_time)

    send_otp_email(recipient_email=db_user.email, user_name=db_user.name, otp=otp)

    return {"message": f"OTP sent successfully to {db_user.email}"}


# --- OTP Verification Endpoint ---
@auth_router.post("/verify-otp", response_model=schemas.TokenResponse)
def verify_otp(otp_data: schemas.OtpVerify, db: Session = Depends(get_db)):
    """
    Handles the second step of login: OTP verification.
    - Finds the user by email.
    - Checks if the provided OTP is correct and not expired.
    - If valid, generates a 32-character auth token.
    - Saves the token and its expiration time (7 days) to the database.
    - Returns the auth token to the client.
    """
    db_user = crud.get_user_by_email(db, email=otp_data.email)

    if not db_user or db_user.otp != otp_data.otp:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid OTP.")

    if datetime.utcnow() > db_user.otp_expiration_time:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="OTP has expired. Please regenerate it.")

    token = str(uuid.uuid4().hex)
    token_expiration = datetime.utcnow() + timedelta(days=7)

    crud.update_user_token(db, db_user=db_user, token=token, expiration=token_expiration)

    return {
        "message": f"Welcome, {db_user.name}!",
        "auth_token": token,
        "role": db_user.role
    }

