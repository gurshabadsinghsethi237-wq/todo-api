# TaskFlow API — Modular FastAPI Backend with JWT Auth

A production-structured RESTful Task Management API built with **FastAPI**, **SQLModel**, **JWT Authentication**, **Pytest**, and **Docker**.

## Features
- **Secure Authentication:** User registration and OAuth2 password login with `bcrypt` password hashing and JWT access tokens.
- **User-Isolated CRUD:** Full Create, Read (with pagination), Update, and Delete endpoints where users can only access their own tasks.
- **Modular Architecture:** Clean separation of concerns across configuration, database sessions, ORM models, Pydantic schemas, security utilities, and feature routers.
- **Automated Testing & CI:** End-to-end integration tests with `pytest` and automated test runs via GitHub Actions.
- **Containerized:** Ready for deployment anywhere using `Dockerfile`.

## Project Structure
```text
todo-api/
├── app/
│   ├── config.py        # Environment variable loading
│   ├── database.py      # Database engine & session dependency
│   ├── models.py        # SQLModel database tables (User, Task)
│   ├── schemas.py       # Request/response validation models
│   ├── security.py      # Password hashing & JWT verification
│   ├── routers/
│   │   ├── auth.py      # /auth/register & /auth/login
│   │   └── tasks.py     # /tasks CRUD endpoints
│   └── main.py          # FastAPI app initialization & lifespan
├── tests/
│   └── test_api.py      # Pytest integration test suite
├── Dockerfile
└── requirements.txt
```

## Quick Start (Local)
```bash
git clone https://github.com<your-username>/todo-api.git
cd todo-api
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open `http://127.0.0` in your browser to explore the interactive Swagger UI.

## Run Tests
```bash
pytest
```
