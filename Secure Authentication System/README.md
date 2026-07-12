# Secure Authentication System

A simple backend authentication system built using Python and Flask.

The application allows users to register, log in, and access protected routes using JWT authentication. User passwords are securely hashed using bcrypt and stored in a PostgreSQL database.

## Technologies Used

- Python
- Flask
- PyJWT
- bcrypt
- PostgreSQL
- psycopg2

## Features

- User registration
- Secure password hashing using bcrypt
- User login
- JWT token generation
- JWT token verification
- Protected routes
- Token expiration
- PostgreSQL database storage

## Project Structure

```text
secure-auth/
│
├── app.py
├── auth.py
├── database.py
├── requirements.txt
└── README.md
```

## Installation

Clone or download the project and open the project folder.

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## PostgreSQL Setup

Create a PostgreSQL database:

```sql
CREATE DATABASE auth_db;
```

Update the PostgreSQL connection details in `database.py`:

```python
return psycopg2.connect(
    host="localhost",
    database="auth_db",
    user="postgres",
    password="your_password"
)
```

## Running the Application

Run the Flask application:

```bash
python app.py
```

The server will start at:

```text
http://127.0.0.1:5000
```

## API Endpoints

### Register User

```text
POST /register
```

Example request:

```json
{
  "name": "John Doe",
  "email": "example@example.com",
  "password": "password123"
}
```

### Login User

```text
POST /login
```

Example request:

```json
{
  "email": "example@example.com",
  "password": "password123"
}
```

A successful login returns a JWT token.

### Access Protected Profile

```text
GET /profile
```

Add the JWT token to the Authorization header:

```text
Authorization: Bearer JWT_TOKEN
```

## How Authentication Works

```text
User Registration
       ↓
Password Hashing
       ↓
PostgreSQL Database

User Login
       ↓
Verify Password
       ↓
Generate JWT Token

Protected Route
       ↓
Verify JWT Token
       ↓
Allow Access
```

## Security

Passwords are hashed using bcrypt before being stored in the database.

JWT tokens are used to authenticate users when accessing protected routes.

Tokens automatically expire after one hour.

## Purpose

The purpose of this project is to demonstrate secure user registration, password hashing, JWT-based authentication, protected API routes, and PostgreSQL database integration using Python and Flask.
