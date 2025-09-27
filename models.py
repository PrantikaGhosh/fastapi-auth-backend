# --- Python Standard Library Imports ---
from datetime import datetime
import enum

# --- Third-Party Imports ---
from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.orm import declarative_base

# --- Project Imports ---
# CHANGE: Removed the dot from this import. This is the fix.
from database import Base


# Define the possible roles using a Python Enum.
# This ensures that only these specific string values can be stored in the 'role' column.
class Role(str, enum.Enum):
    student = "student"
    faculty_admin = "faculty admin"
    government = "government"


# Define the User database model.
# This class corresponds to the 'users' table in our MySQL database.
class User(Base):
    __tablename__ = "users"

    # --- Table Columns ---
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    # The role column uses the Enum defined above.
    role = Column(Enum(Role), nullable=False)

    # --- OTP Fields ---
    # These can be null because they are only populated during the login process.
    otp = Column(String(6), nullable=True)
    otp_expiration_time = Column(DateTime, nullable=True)

    # --- Auth Token Fields ---
    # These are also nullable and are only populated after a successful OTP verification.
    auth_token = Column(String(32), nullable=True)
    auth_token_expiration_time = Column(DateTime, nullable=True)



