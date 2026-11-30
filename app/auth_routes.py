from fastapi import APIRouter, HTTPException, Form
from jose import jwt
from datetime import datetime, timedelta,timezone
from .db import create_user, verify_user
import os
from dotenv import load_dotenv
from pathlib import Path
router = APIRouter()
env_path = Path(__file__).resolve().parent.parent / ".env"

print("ENV PATH =", env_path)

load_dotenv(dotenv_path=env_path)


#SECRET_KEY signs tokens; keep it secret (environment variable in production).
SECRET_KEY = os.getenv("SECRET_KEY")  # change in prod
ALGORITHM = "HS256"

print("SECRET_KEY =====================================================", SECRET_KEY)
print("TYPE =====================================================", type(SECRET_KEY))
def create_jwt(username: str):
    payload = {
        "sub": username,
        "exp": datetime.now(timezone.utc) + timedelta(hours=12)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM) #The returned string is the token the frontend stores and re-sends

@router.post("/register")
async def register(username: str = Form(...), password: str = Form(...)):
    success = create_user(username, password)
    if not success:
        raise HTTPException(status_code=400, detail="Username already exists")
    return {"message": "User registered successfully"}

@router.post("/login")
async def login(username: str = Form(...), password: str = Form(...)):
    if not verify_user(username, password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_jwt(username)
    return {"access_token": token, "token_type": "bearer"}


