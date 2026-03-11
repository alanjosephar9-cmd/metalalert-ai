from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class UserCreate(BaseModel):
    email: str
    password: str
    name: str

@router.post("/register")
def register_user(user: UserCreate):
    return {"message": "User registered successfully."}

@router.post("/login")
def login_user():
    return {"token": "dummy_token"}

@router.get("/me")
def get_user_profile():
    return {"email": "test@example.com", "name": "Test User"}
