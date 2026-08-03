from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import date
import uuid

app = FastAPI(
    title="Smart Expense Tracker API",
    description="A REST API to manage personal expenses"
)

class Expense(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    amount: float = Field(gt=0, description="Amount must be greater than zero")
    category: str
    date: date

class ExpenseCreate(BaseModel):
    title: str
    amount: float = Field(gt=0)
    category: str
    date: date

class SummaryResponse(BaseModel):
    total_amount: float
    by_category: Dict[str, float]

# In-memory database
expenses_db: Dict[str, Expense] = {}

@app.post("/expenses", response_model=Expense, status_code=201)
def add_expense(expense_in: ExpenseCreate):
    new_expense = Expense(**expense_in.model_dump())
    expenses_db[new_expense.id] = new_expense
    return new_expense

@app.get("/expenses", response_model=List[Expense])
def get_expenses(category: Optional[str] = Query(None, description="Filter by category")):
    if category:
        return [exp for exp in expenses_db.values() if exp.category.lower() == category.lower()]
    return list(expenses_db.values())

@app.get("/expenses/totals", response_model=SummaryResponse)
def get_totals():
    total_amount = sum(exp.amount for exp in expenses_db.values())
    by_category: Dict[str, float] = {}
    for exp in expenses_db.values():
        by_category[exp.category] = by_category.get(exp.category, 0.0) + exp.amount
    return {"total_amount": round(total_amount, 2), "by_category": by_category}

@app.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: str):
    if expense_id not in expenses_db:
        raise HTTPException(status_code=404, detail="Expense not found")
    del expenses_db[expense_id]
    return None
    