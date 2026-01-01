# Backend Developer Intern Assignment

## Overview
This project is a secure and scalable REST API built as part of the Backend Developer Intern assignment.  
It includes JWT-based authentication, role-based access control, and CRUD operations for a secondary entity (Tasks).  
A simple React frontend is included to demonstrate and interact with the backend APIs.

---

## Tech Stack

### Backend
- FastAPI
- Python 3.x
- MongoDB
- JWT Authentication
- Passlib (password hashing)
- Pydantic (validation)
- Swagger (API documentation)

### Frontend
- React.js
- Axios
- React Router

---

## Features

### Authentication & Authorization
- User registration and login
- Password hashing
- JWT access token authentication
- Role-based access (User / Admin)

### Task Management (CRUD)
- Create tasks
- View tasks
- Update tasks
- Delete tasks
- Users can access only their own tasks
- Admin can access all tasks

### Frontend UI
- Register & Login pages
- Protected dashboard (JWT required)
- Full CRUD operations on tasks
- Logout functionality
- Error & success messages

---

## API Documentation
Swagger UI is available at:
http://127.0.0.1:8000/docs


---

## Project Structure (Backend)

app/
├── main.py
├── core/
│ ├── auth_dependency.py
│ └── security.py
├── routes/
│ ├── auth_routes.py
│ ├── user_routes.py
│ └── task_routes.py
├── schemas/
├── models/
├── database.py


---

## Setup Instructions

### Backend
```bash

cd Backend-Task
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
