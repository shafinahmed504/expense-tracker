from fastapi import FastAPI
from app.modules.auth.authRoutes import router as authRouter
from app.modules.users.user_routes import router as userRouter

app=FastAPI()
app.include_router(authRouter)
app.include_router(userRouter)



@app.get("/")
def hello_world():
    return "Hello world"