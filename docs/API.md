# API Reference

Base URL for local development: `http://127.0.0.1:8000`

Interactive documentation is available at `/docs` (Swagger UI) and `/redoc`.

## General

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |

## Expenses

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/expenses` | Create an expense |
| GET | `/expenses` | List expenses |
| GET | `/expenses/{expense_id}` | Get one expense |
| PUT | `/expenses/{expense_id}` | Replace an expense |
| DELETE | `/expenses/{expense_id}` | Delete an expense |

### Create expense

`POST /expenses`

Request body:

```json
{
  "title": "Groceries",
  "amount": 850,
  "category": "Food",
  "expense_date": "2026-12-27",
  "notes": "Weekly shopping"
}
```

The API validates that title and category are not empty, amount is greater than zero, and optional notes stay within the documented length limit. A successful request returns `201 Created`.

### List and filter

`GET /expenses?category=Food&skip=0&limit=100`

- `category`: optional, case-insensitive category filter.
- `skip`: number of records to skip (default: 0).
- `limit`: maximum records to return (default: 100, maximum: 500).

### Update and delete

Use the expense ID in the URL. Updating uses the same request body as creating. A missing ID returns `404 Not Found`. A successful delete returns `204 No Content`.

## Reports

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/summary` | Total spending and category breakdown |

Example response:

```json
{
  "total_expenses": 2,
  "total_amount": 1100,
  "categories": [
    {
      "category": "Food",
      "total": 850,
      "count": 1
    },
    {
      "category": "Utilities",
      "total": 250,
      "count": 1
    }
  ]
}
```

## Error responses

- `422 Unprocessable Entity`: request validation failed.
- `404 Not Found`: requested expense ID does not exist.
