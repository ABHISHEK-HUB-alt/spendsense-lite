# SpendSense Lite 💸
### Expense Tracking REST API built with Python & FastAPI

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Tests](https://github.com/ABHISHEK-HUB-alt/spendsense-lite/actions/workflows/tests.yml/badge.svg)](https://github.com/ABHISHEK-HUB-alt/spendsense-lite/actions/workflows/tests.yml)

SpendSense Lite is a lightweight backend application for recording and reviewing personal expenses. It demonstrates REST API design, request validation, relational data persistence, filtering, reporting, and automated testing.

> **Project status:** Backend API implementation. A separate web or mobile frontend is not included in this repository.

## ✨ Features

- Create, view, update, and delete expense records (CRUD).
- Persist records in a local SQLite database.
- Validate request data with Pydantic.
- Filter expenses by category (case-insensitive).
- Paginate list results with `skip` and `limit`.
- Generate total spending and category-wise summaries.
- Interactive Swagger UI and ReDoc API documentation.
- Automated API tests and GitHub Actions workflow.

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application language |
| FastAPI | REST API framework |
| Pydantic | Request and response validation |
| SQLite | Persistent local database |
| Uvicorn | ASGI development server |
| Pytest + HTTPX | Automated API testing |
| GitHub Actions | Continuous integration |

## 🗂️ Project Structure

```text
spendsense-lite/
├── .github/
│   └── workflows/
│       └── tests.yml       # Run tests on pushes and pull requests
├── docs/
│   └── API.md              # Endpoint reference and examples
├── tests/
│   └── test_main.py        # API tests
├── .env.example            # Optional database path setting
├── .gitignore
├── database.py             # SQLite connection and initialization
├── main.py                 # FastAPI routes and application setup
├── schemas.py              # Pydantic data models
├── requirements.txt
└── README.md
```

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/ABHISHEK-HUB-alt/spendsense-lite.git
cd spendsense-lite
```

### 2. Create a virtual environment

**Windows PowerShell**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the API

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`. The SQLite database is created automatically when the application starts.

| Resource | URL |
|---|---|
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| Health check | http://127.0.0.1:8000/health |

## 🔌 API Overview

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | API health check |
| POST | `/expenses` | Create an expense |
| GET | `/expenses` | List expenses |
| GET | `/expenses/{expense_id}` | Retrieve one expense |
| PUT | `/expenses/{expense_id}` | Update an expense |
| DELETE | `/expenses/{expense_id}` | Delete an expense |
| GET | `/summary` | Spending and category summary |

### Create an expense

`POST /expenses`

```json
{
  "title": "Groceries",
  "amount": 850,
  "category": "Food",
  "expense_date": "2026-12-27",
  "notes": "Weekly shopping"
}
```

### Filter and paginate

`GET /expenses?category=Food&skip=0&limit=20`

- `category` — optional category filter.
- `skip` — number of records to skip (default: 0).
- `limit` — number of records to return (default: 100; maximum: 500).

### Summary

`GET /summary` returns the number of expenses, total amount, and totals grouped by category.

See [docs/API.md](docs/API.md) for request/response details and error codes.

## 🧪 Run Tests

```bash
pytest -q
```

Tests use a temporary SQLite database, so they do not modify your local expense data. GitHub Actions runs the test suite on pushes and pull requests to `main`.

## ⚙️ Configuration

By default, the app creates `spendsense.db` in the project directory. To use another location, set the optional `SPENDSENSE_DB_PATH` environment variable before starting the server.

**PowerShell**
```powershell
$env:SPENDSENSE_DB_PATH = "data/spendsense.db"
uvicorn main:app --reload
```

## 🔒 Current Scope

This is a learning/demo backend. It currently has no user accounts, authentication, cloud database, or production deployment configuration. The local SQLite database is intended for development and demonstration.

## 🛣️ Possible Next Improvements

- Add user registration and authentication.
- Add monthly budgets and spending limits.
- Add CSV export and date-range reports.
- Build a responsive frontend dashboard.
- Add database migrations and deployment configuration.

## 👨‍💻 Author

**Abhishek S Nayak**  
[GitHub](https://github.com/ABHISHEK-HUB-alt) · [LinkedIn](https://www.linkedin.com/in/abhishek-s-nayak-7bb5a8331/)

If you find this project useful, consider giving it a ⭐.
