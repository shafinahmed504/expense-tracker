from fastapi import APIRouter,Depends
from pydantic import BaseModel
from app.middleware.auth import auth
from app.modules.categories.categories_services import create_category as create_category_service 
from app.modules.categories.categories_services import get_categories as get_category_service 
from app.modules.categories.categories_services import delete_category as delete_category_service
from app.modules.categories.categories_services import update_category as update_category_service

router=APIRouter()

class categoryInput(BaseModel):
    name:str



@router.post("/create-category")
def create_category(data:categoryInput,user=Depends(auth('user'))):
    user_id=int(user["sub"])
    create_category_service(user_id,data)
    

@router.get("/get-categories")
def get_categories(user=Depends(auth('user'))):
    user_id=int(user["sub"])
    return get_category_service(user_id)

@router.delete("/delete-category/{id}")
def delete_category(id: int, user=Depends(auth("user"))):
    user_id = int(user["sub"])
    return delete_category_service(user_id, id)

@router.put("/update-category/{id}")
def update_category(id: int, data: categoryInput,user=Depends(auth("user")),):
    user_id = int(user["sub"])
    return update_category_service(user_id, id, data)