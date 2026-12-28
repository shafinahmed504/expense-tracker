from fastapi import FastAPI
from app.modules.auth.authRoutes import router as authRouter
from app.modules.users.user_routes import router as userRouter
from app.modules.categories.categories_routes import router as categoryRouter

app=FastAPI()
app.include_router(authRouter)
app.include_router(userRouter)
app.include_router(categoryRouter)



@app.get("/")
def hello_world():
    return "Hello world"