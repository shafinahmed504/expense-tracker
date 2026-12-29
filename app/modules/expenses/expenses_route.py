from datetime import date
from decimal import Decimal

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from app.middleware.auth import auth
from app.modules.expenses.expenses_service import (
    create_expense as create_expense_service,
    get_expenses as get_expenses_service,
    delete_expense as delete_expense_service,
    update_expense as update_expense_service,
)

router = APIRouter()


class expenseInput(BaseModel):
    category_id: int | None = None
    title: str
    amount: Decimal = Field(gt=0)
    date_of_expense: date
    note: str | None = None

class expenseUpdateInput(BaseModel):
    category_id: int | None = None
    title: str | None = None
    amount: Decimal | None = Field(default=None, gt=0)
    date_of_expense: date | None = None
    note: str | None = None

@router.post("/create-expense")
def create_expense(data: expenseInput, user=Depends(auth("user"))):
    user_id = int(user["sub"])
    return create_expense_service(user_id, data)


@router.get("/get-expenses")
def get_expenses(user=Depends(auth("user"))):
    user_id = int(user["sub"])
    return get_expenses_service(user_id)


@router.delete("/delete-expense/{id}")
def delete_expense(id: int, user=Depends(auth("user"))):
    user_id = int(user["sub"])
    return delete_expense_service(user_id, id)


@router.put("/update-expense/{id}")
def update_expense(id: int, data: expenseInput, user=Depends(auth("user"))):
    user_id = int(user["sub"])
    return update_expense_service(user_id, id, data)