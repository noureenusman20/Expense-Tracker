from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from model import Expense as ExpenseModel
from schemas import Expense as ExpenseSchema

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/add_expense")
def add_expense(expense: ExpenseSchema, db: Session = Depends(get_db)):
    record = ExpenseModel(
        item=expense.item,
        amount=expense.amount,
        category=expense.category
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return (record)



