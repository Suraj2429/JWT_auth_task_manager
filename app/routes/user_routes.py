from fastapi import APIRouter, Depends
from app.core.auth_dependency import get_current_user

user_router = APIRouter()

@user_router.get("/protected")
def protected(user=Depends(get_current_user)):
    return {
        "message": "Access granted",
        "user": user
    }
