# FastAPI & MySQL Authentication Backend (Role-Based)

This is a complete backend API for a **role-based, passwordless, OTP authentication system** built with **Python, FastAPI, and MySQL**.  
It uses **SQLAlchemy** for database interactions and **SMTP** for sending emails.

---

## ✨ Features  

- **Role-Based User Signup:** Registers a new user with a name, email, and a specific role (student, faculty, admin, government).  
- **Role-Validated Login:** When logging in, the user must specify their role, which is validated against their stored role in the database.  
- **OTP Verification:** Verifies the OTP to complete the login and issues a secure JWT authentication token that includes the user's role in its payload.  
- **OTP Regeneration:** Allows users to request a new OTP.  
- **Modern Tech Stack:** Built with FastAPI for high performance and automatic API documentation.  

---

## 🚀 Setup & Installation  

### Prerequisites  

- Python 3.8+  
- MySQL Database  
- An SMTP service to send emails (like a Gmail account)

---

### Steps  

1. **Clone/Download** the code and navigate into the project directory.  

2. **Create and activate a virtual environment:**  

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

3. **Install dependencies:**  

```bash
pip install -r requirements.txt
```

4. **Set up your MySQL Database:**  

```sql
CREATE DATABASE auth_db;
```

5. **Set up Environment Variables:**  
Create a `.env` file from `.env.example` and fill in your credentials.  

6. **Run the application:**  

```bash
uvicorn main:app --reload
```

7. **Access the API Docs:**  
Go to [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs). You will see the interactive API documentation.

---

## 📂 File Structure  

```
/fastapi-auth
|-- venv/
|-- .env                    # Your secret credentials
|-- .env.example            # Example environment variables
|-- auth_router.py          # Defines all API routes (/signup, /login, etc.)
|-- crud.py                 # Functions to interact with the database (Create, Read, Update)
|-- database.py             # Database connection and session setup
|-- email_service.py        # Logic for sending OTP emails
|-- main.py                 # The main FastAPI application entry point
|-- models.py               # SQLAlchemy database table models
|-- requirements.txt        # List of Python package dependencies
|-- schemas.py              # Pydantic models for data validation
`-- README.md               # This file
```

---

## 📖 API Endpoints  

### 1. **POST /signup**  

**Description:** Registers a new user with a specific role.  

**Request Body:**  
```json
{
  "name": "Your Name",
  "email": "user@example.com",
  "role": "student"
}
```

> **Note:** `role` must be one of: `student`, `faculty`, `admin`, `government`.

**Success Response (201 Created):**  
```json
{"message": "User registered successfully!", "email": "user@example.com"}
```

**Error Response (409 Conflict):**  
```json
{"detail": "Already registered.. Please Log in"}
```

---

### 2. **POST /login**  

**Description:** Starts the login process by validating the user's role and sending an OTP.  

**Request Body:**  
```json
{
  "email": "user@example.com",
  "role": "student"
}
```

**Success Response (200 OK):**  
```json
{"message": "OTP sent to your email. It will expire in 5 minutes."}
```

**Error Responses:**  

- 404 Not Found: `"User not registered. Please sign up first."`  
- 403 Forbidden: `"You are not authorized to log in as a {role}."`  

---

### 3. **POST /verify-otp**  

**Description:** Verifies the OTP and logs the user in. The returned token contains the user's role.  

**Request Body:**  
```json
{"email": "user@example.com", "otp": "123456"}
```

**Success Response (200 OK):**  
```json
{
  "message": "Welcome Your Name!",
  "access_token": "your.jwt.token.with.role.inside",
  "token_type": "bearer"
}
```

**Error Responses:**  

- 401 Unauthorized: `"OTP is incorrect"`  
- 401 Unauthorized: `"OTP expired.. pls regenerate it"`  

---
