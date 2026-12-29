from datetime import date
from decimal import Decimal

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.middleware.auth import auth
from app.modules.budgets.budget_service import (
    create_budget as create_budget_service,
    get_budgets as get_budgets_service,
    delete_budget as delete_budget_service,
    update_budget as update_budget_service,
)

router = APIRouter()


class budgetInput(BaseModel):
    category_id: int
    month: date
    amount: Decimal





@router.post("/create-budget")
def create_budget(data: budgetInput, user=Depends(auth("user"))):
    user_id = int(user["sub"])
    return create_budget_service(user_id, data)


@router.get("/get-budgets")
def get_budgets(user=Depends(auth("user"))):
    user_id = int(user["sub"])
    return get_budgets_service(user_id)


@router.delete("/delete-budget/{id}")
def delete_budget(id: int, user=Depends(auth("user"))):
    user_id = int(user["sub"])
    return delete_budget_service(user_id, id)


@router.put("/update-budget/{id}")
def update_budget(id: int, data: budgetInput, user=Depends(auth("user"))):
    user_id = int(user["sub"])
    return update_budget_service(user_id, id, data)