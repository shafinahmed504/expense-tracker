from fastapi import FastAPI
from app.modules.auth.authRoutes import router as authRouter
from app.modules.users.user_routes import router as userRouter
from app.modules.categories.categories_routes import router as categoryRouter
from app.modules.expenses.expenses_route import router as expenseRouter
from app.modules.budgets.budget_route import router as budgetRouter
from app.modules.reports.report_routes import router as reportRouter

app=FastAPI()
app.include_router(authRouter)
app.include_router(userRouter)
app.include_router(categoryRouter)
app.include_router(expenseRouter)
app.include_router(budgetRouter)
app.include_router(reportRouter)



@app.get("/")
def hello_world():
    return "Hello world"