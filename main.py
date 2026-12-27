"""SpendSense Lite — a small expense tracker REST API."""
from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI, HTTPException, Query, Response, status

from database import get_connection, initialize_database
from schemas import ExpenseCreate, ExpenseResponse, ExpenseSummary, ExpenseUpdate


@asynccontextmanager
async def lifespan(_: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title="SpendSense Lite API",
    description="Track expenses with Python, FastAPI, Pydantic, and SQLite.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/", tags=["General"])
def root():
    return {"message": "Welcome to SpendSense Lite API", "docs": "/docs", "health": "/health"}


@app.get("/health", tags=["General"])
def health_check():
    return {"status": "healthy"}


@app.post("/expenses", response_model=ExpenseResponse, status_code=status.HTTP_201_CREATED, tags=["Expenses"])
def create_expense(expense: ExpenseCreate):
    values = expense.model_dump()
    with get_connection() as connection:
        cursor = connection.execute(
            """INSERT INTO expenses (title, amount, category, expense_date, notes)
               VALUES (?, ?, ?, ?, ?)""",
            (values["title"], values["amount"], values["category"],
             values["expense_date"].isoformat(), values["notes"]),
        )
        row = connection.execute(
            "SELECT * FROM expenses WHERE id = ?", (cursor.lastrowid,)
        ).fetchone()
    return dict(row)


@app.get("/expenses", response_model=list[ExpenseResponse], tags=["Expenses"])
def list_expenses(
    category: Optional[str] = Query(default=None, min_length=2, max_length=50),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
):
    with get_connection() as connection:
        if category:
            rows = connection.execute(
                """SELECT * FROM expenses WHERE LOWER(category) = LOWER(?)
                   ORDER BY expense_date DESC, id DESC LIMIT ? OFFSET ?""",
                (category, limit, skip),
            ).fetchall()
        else:
            rows = connection.execute(
                """SELECT * FROM expenses ORDER BY expense_date DESC, id DESC
                   LIMIT ? OFFSET ?""",
                (limit, skip),
            ).fetchall()
    return [dict(row) for row in rows]


@app.get("/expenses/{expense_id}", response_model=ExpenseResponse, tags=["Expenses"])
def get_expense(expense_id: int):
    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM expenses WHERE id = ?", (expense_id,)
        ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    return dict(row)


@app.put("/expenses/{expense_id}", response_model=ExpenseResponse, tags=["Expenses"])
def update_expense(expense_id: int, expense: ExpenseUpdate):
    values = expense.model_dump()
    with get_connection() as connection:
        exists = connection.execute(
            "SELECT id FROM expenses WHERE id = ?", (expense_id,)
        ).fetchone()
        if exists is None:
            raise HTTPException(status_code=404, detail="Expense not found")
        connection.execute(
            """UPDATE expenses SET title = ?, amount = ?, category = ?,
               expense_date = ?, notes = ? WHERE id = ?""",
            (values["title"], values["amount"], values["category"],
             values["expense_date"].isoformat(), values["notes"], expense_id),
        )
        row = connection.execute(
            "SELECT * FROM expenses WHERE id = ?", (expense_id,)
        ).fetchone()
    return dict(row)


@app.delete(
    "/expenses/{expense_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
    tags=["Expenses"],
)
def delete_expense(expense_id: int):
    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM expenses WHERE id = ?", (expense_id,)
        )
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Expense not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.get("/summary", response_model=ExpenseSummary, tags=["Reports"])
def expense_summary():
    with get_connection() as connection:
        totals = connection.execute(
            "SELECT COUNT(*) AS count, COALESCE(SUM(amount), 0) AS total FROM expenses"
        ).fetchone()
        rows = connection.execute(
            """SELECT category, SUM(amount) AS total, COUNT(*) AS count
               FROM expenses GROUP BY category ORDER BY total DESC"""
        ).fetchall()
    return {
        "total_expenses": totals["count"],
        "total_amount": round(totals["total"], 2),
        "categories": [
            {"category": row["category"], "total": round(row["total"], 2), "count": row["count"]}
            for row in rows
        ],
    }
