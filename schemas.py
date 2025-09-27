# --- Python Standard Library Imports ---
from typing import Optional

# --- Third-Party Imports ---
# BaseModel is the core class we inherit from to create Pydantic models.
from pydantic import BaseModel, EmailStr

# --- Project Imports ---
# CHANGE: Removed the dot from this import
from models import Role


# --- Base Schema ---
# This schema contains fields that are common to other schemas.
# It helps to avoid repeating code.
class UserBase(BaseModel):
    email: EmailStr  # Pydantic validates that this is a valid email format.


# --- Schema for Creating a New User (Signup) ---
# This defines the exact structure of the JSON payload for the /signup endpoint.
class UserCreate(UserBase):
    name: str
    # The role must be one of the values from our Role enum.
    role: Role


# --- Schema for Logging In ---
# This defines the structure for the /login endpoint.
# The user must provide both their email and the role they are trying to access.
class UserLogin(UserBase):
    role: Role


# --- Schema for Verifying OTP ---
# This defines the structure for the /verify-otp endpoint.
class OtpVerify(UserBase):
    otp: str


# --- Schema for Displaying User Information ---
# This controls what user data is returned from our API endpoints.
# Notice we are not including sensitive fields like otp, otp_expiration, etc.
class User(UserBase):
    id: int
    name: str
    role: Role

    class Config:
        # This tells Pydantic to work with SQLAlchemy ORM models.
        # It allows you to directly return a User database object from an endpoint,
        # and Pydantic will automatically convert it to a JSON response
        # based on this schema.
        from_attributes = True


# --- Schema for the Auth Token Response ---
# This defines the structure of the successful login response.
# It now returns a welcome message, the UUID token, and the user's role.
class TokenResponse(BaseModel):
    message: str
    auth_token: str
    role: Role

