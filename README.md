# SpendSense Lite

A lightweight expense-tracking REST API built with **Python** and **FastAPI**. The current version lets clients retrieve expenses and add new expense records.

## Features
- Retrieve all expenses with `GET /expenses`.
- Add an expense with `POST /expenses`.
- Validate incoming expense data using Pydantic.
- Return the created expense and a success message.

## Tech Stack
- Python
- FastAPI
- Pydantic
- Uvicorn (ASGI server)

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/ABHISHEK-HUB-alt/spendsense-lite.git
cd spendsense-lite
```

### 2. Create and activate a virtual environment
Windows PowerShell:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

macOS/Linux:
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install fastapi uvicorn
```

### 4. Start the API
```bash
uvicorn main:app --reload
```

Open the interactive API documentation at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/expenses` | Return the current expense list |
| POST | `/expenses` | Add an expense |

### Example request
```json
{
  "title": "Groceries",
  "amount": 850,
  "category": "Food"
}
```

## Current Limitations
- Expenses are stored in an in-memory Python list.
- Data resets when the application restarts.
- Authentication, persistent database storage, and update/delete endpoints are not implemented yet.

## Planned Improvements
- Add database persistence.
- Add update and delete operations.
- Add user authentication and expense summaries.

---
Maintained by [Abhishek S Nayak](https://github.com/ABHISHEK-HUB-alt).