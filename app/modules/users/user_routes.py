from fastapi import APIRouter
from app.modules.users.user_services import get_users as get_users_services
from app.modules.users.user_services import get_users_by_id as get_users_by_id_services

router=APIRouter()

@router.get("/get-users")
def get_users():
    return get_users_services()


@router.get("/get-users/{id}")
def get_users_by_id(id:int):
    return get_users_by_id_services(id)

@router.delete("/delete-user/{id}")
def delete_user(id:int):
    return