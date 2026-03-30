# Task_5.1
from fastapi import FastAPI, Cookie, HTTPException, Form
from fastapi.responses import JSONResponse
from typing import Optional
import uuid

app = FastAPI()

valid_users = {
    "user123": "password123"
}

@app.post("/login")
async def login(
    username: str = Form(...),
    password: str = Form(...)
):
    if username in valid_users and valid_users[username] == password:
        session_token = str(uuid.uuid4())
        
        response = JSONResponse(content={"message": "Login successful"})
        response.set_cookie(
            key="session_token",
            value=session_token,
            httponly=True,
            secure=False
        )
        return response
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/user")
async def get_user(session_token: Optional[str] = Cookie(None)):
    if session_token is None:
        raise HTTPException(status_code=401, detail={"message": "Unauthorized"})
    
    if session_token:
        return {
            "username": "user123",
            "email": "user@example.com",
            "profile": "User profile information"
        }
    else:
        raise HTTPException(status_code=401, detail={"message": "Unauthorized"})