from fastapi import APIRouter,Depends
from pydantic import BaseModel
from datetime import date
from app.modules.reports.report_service import monthly_spending_by_category as monthly_spending_by_category_service
from app.modules.reports.report_service import monthly_budget_by_category as monthly_budget_by_category_service
from app.middleware.auth import auth
router=APIRouter()


@router.get("/reports/monthly-spending-by-category/{month}")
def monthly_spending_by_category(month:date,user=Depends(auth('user'))):
    user_id=int(user["sub"])
    return monthly_spending_by_category_service(user_id,month)


@router.get("/reports/monthly-budget-by-category/{month}")
def monthly_budget_by_category(month:date,user=Depends(auth('user'))):
    user_id=int(user['sub'])
    return monthly_budget_by_category_service(month,user_id)
