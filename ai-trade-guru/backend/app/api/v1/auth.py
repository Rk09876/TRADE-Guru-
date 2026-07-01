from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.db.supabase_client import get_supabase

router = APIRouter()


class SignupRequest(BaseModel):
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/signup")
def signup(payload: SignupRequest):
    supabase = get_supabase()
    result = supabase.auth.sign_up({"email": payload.email, "password": payload.password})
    if result.user is None:
        raise HTTPException(status_code=400, detail="Signup failed")
    return {"user_id": result.user.id}


@router.post("/login")
def login(payload: LoginRequest):
    supabase = get_supabase()
    result = supabase.auth.sign_in_with_password(
        {"email": payload.email, "password": payload.password}
    )
    if result.session is None:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": result.session.access_token}
