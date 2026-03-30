# Task_5.2
from fastapi import FastAPI, Cookie, HTTPException, Form
from fastapi.responses import JSONResponse
from typing import Optional
import uuid
from itsdangerous import Signer, BadSignature

app = FastAPI()

SECRET_KEY = "my-secret-key-2024"
signer = Signer(SECRET_KEY)

valid_users = {
    "user123": "password123"
}

@app.post("/login")
async def login(
    username: str = Form(...),
    password: str = Form(...)
):
    if username in valid_users and valid_users[username] == password:
        user_id = str(uuid.uuid4())
        signed_value = signer.sign(user_id).decode('utf-8')
        
        response = JSONResponse(content={"message": "Login successful"})
        response.set_cookie(
            key="session_token",
            value=signed_value,
            httponly=True,
            max_age=3600
        )
        return response
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/profile")
async def get_profile(session_token: Optional[str] = Cookie(None)):
    if session_token is None:
        raise HTTPException(status_code=401, detail={"message": "Unauthorized"})
    
    try:
        user_id = signer.unsign(session_token).decode('utf-8')
        return {
            "user_id": user_id,
            "username": "user123",
            "email": "user@example.com",
            "profile": "User profile information"
        }
    except BadSignature:
        raise HTTPException(status_code=401, detail={"message": "Unauthorized"})