# Smart Expense Tracker API

A lightweight REST API to manage personal expenses, built with FastAPI.

## Folder Structure
```text
your-repo/
├── README.md
├── AI_NOTES.md
├── .gitignore
├── src/
│   ├── __init__.py
│   └── main.py
└── tests/
    ├── __init__.py
    └── test_main.py
```

## Setup & Installation

### 1. Install Dependencies
```bash
pip install fastapi uvicorn pydantic pytest httpx
```

### 2. How to Run the Server
Start the development server using Uvicorn:
```bash
python -m uvicorn src.main:app --reload
```
* **Server Base URL:** `http://127.0.0.1:8000`
* **Interactive API Documentation (OpenAPI/Swagger):** `http://127.0.0.1:8000/docs`

### 3. How to Run Tests
Execute the automated test suite using pytest:
```bash
python -m pytest -v
```