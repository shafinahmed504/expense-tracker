from fastapi import APIRouter
from pydantic import BaseModel
from app.modules.auth.authServices import sign_up as signUpService
from app.modules.auth.authServices import login as loginService

router=APIRouter()

class signUpInput(BaseModel):
    name: str
    email:str
    password:str

class loginInput(BaseModel):    
    email:str
    password:str

@router.post("/auth/sign-up")
def sign_up(signup_data:signUpInput):
    return signUpService(signup_data)
    
@router.post("/auth/login")
def user_login(login_data:loginInput):
    return loginService(login_data)

