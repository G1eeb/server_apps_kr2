# Task_5.3
from fastapi import FastAPI, Cookie, HTTPException, Form, Response
from fastapi.responses import JSONResponse
from typing import Optional
import uuid
import time
from itsdangerous import Signer, BadSignature

app = FastAPI()

SECRET_KEY = "my-secret-key-2024"
signer = Signer(SECRET_KEY)

valid_users = {
    "user123": "password123"
}

def create_session_token(user_id: str, timestamp: int) -> str:
    value = f"{user_id}.{timestamp}"
    signature = signer.sign(value).decode('utf-8')
    return f"{value}.{signature.split('.')[-1]}"

def verify_session_token(token: str):
    try:
        parts = token.split('.')
        if len(parts) != 3:
            raise BadSignature("Invalid format")
        
        user_id = parts[0]
        timestamp_str = parts[1]
        signature = parts[2]
        
        expected_value = f"{user_id}.{timestamp_str}"
        expected_signature = signer.sign(expected_value).decode('utf-8').split('.')[-1]
        
        if signature != expected_signature:
            raise BadSignature("Invalid signature")
        
        timestamp = int(timestamp_str)
        current_time = int(time.time())
        
        if current_time - timestamp > 300:
            raise HTTPException(status_code=401, detail={"message": "Session expired"})
        
        return user_id, timestamp
    except (ValueError, BadSignature):
        raise HTTPException(status_code=401, detail={"message": "Invalid session"})

def should_update_session(last_activity: int) -> bool:
    current_time = int(time.time())
    time_passed = current_time - last_activity
    return 180 <= time_passed < 300

@app.post("/login")
async def login(
    username: str = Form(...),
    password: str = Form(...)
):
    if username in valid_users and valid_users[username] == password:
        user_id = str(uuid.uuid4())
        current_time = int(time.time())
        session_token = create_session_token(user_id, current_time)
        
        response = JSONResponse(content={"message": "Login successful"})
        response.set_cookie(
            key="session_token",
            value=session_token,
            httponly=True,
            secure=False,
            max_age=300
        )
        return response
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/profile")
async def get_profile(
    response: Response,
    session_token: Optional[str] = Cookie(None)
):
    if session_token is None:
        response.status_code = 401
        return {"message": "Session expired"}
    
    try:
        user_id, last_activity = verify_session_token(session_token)
        
        if should_update_session(last_activity):
            new_timestamp = int(time.time())
            new_session_token = create_session_token(user_id, new_timestamp)
            response.set_cookie(
                key="session_token",
                value=new_session_token,
                httponly=True,
                secure=False,
                max_age=300
            )
        
        return {
            "user_id": user_id,
            "username": "user123",
            "email": "user@example.com",
            "profile": "User profile information"
        }
    except HTTPException as e:
        response.status_code = e.status_code
        return e.detail