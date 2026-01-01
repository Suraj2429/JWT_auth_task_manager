from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.database import user_collection
from app.core.security import hash_password, verify_password, create_access_token

auth_router = APIRouter()

# -------- SCHEMAS --------
class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str

class LoginRequest(BaseModel):
    email: str
    password: str


# -------- REGISTER --------
@auth_router.post("/register")
def register(data: RegisterRequest):
    if user_collection.find_one({"email": data.email}):
        raise HTTPException(status_code=400, detail="Email already exists")

    user_collection.insert_one({
        "name": data.name,
        "email": data.email,
        "password": hash_password(data.password),
        "role": "user"
    })

    return {"message": "User registered successfully"}


# -------- LOGIN --------
@auth_router.post("/login")
def login(data: LoginRequest):
    user = user_collection.find_one({"email": data.email})

    if not user or not verify_password(data.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({
        "user_id": str(user["_id"]),
        "role": user["role"]
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }
