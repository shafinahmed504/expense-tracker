from fastapi import FastAPI
from app.modules.auth.authRoutes import router as authRouter

app=FastAPI()
app.include_router(authRouter)



@app.get("/")
def hello_world():
    return "Hello world"