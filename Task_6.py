# Task_5.4
from fastapi import FastAPI, HTTPException, Header, Request
from typing import Optional
import re

app = FastAPI()

def validate_accept_language(accept_language: str) -> bool:
    pattern = r'^[a-z]{2}(-[A-Z]{2})?(,[a-z]{2}(-[A-Z]{2})?;q=[0-9]\.[0-9])*$'
    return bool(re.match(pattern, accept_language))

@app.get("/headers")
async def get_headers(
    request: Request,
    user_agent: Optional[str] = Header(None),
    accept_language: Optional[str] = Header(None)
):
    if user_agent is None:
        raise HTTPException(status_code=400, detail="User-Agent header is required")
    
    if accept_language is None:
        raise HTTPException(status_code=400, detail="Accept-Language header is required")
    
    if not validate_accept_language(accept_language):
        raise HTTPException(status_code=400, detail="Invalid Accept-Language format")
    
    return {
        "User-Agent": user_agent,
        "Accept-Language": accept_language
    }