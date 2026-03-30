# Task_5.5
from fastapi import FastAPI, HTTPException, Header, Response
from pydantic import BaseModel, Field, validator
from datetime import datetime
import re

app = FastAPI()

class CommonHeaders(BaseModel):
    user_agent: str = Field(..., alias="User-Agent")
    accept_language: str = Field(..., alias="Accept-Language")
    
    @validator("accept_language")
    def validate_accept_language(cls, v):
        pattern = r'^[a-z]{2}(-[A-Z]{2})?(,[a-z]{2}(-[A-Z]{2})?;q=[0-9]\.[0-9])*$'
        if not re.match(pattern, v):
            raise HTTPException(status_code=400, detail="Invalid Accept-Language format")
        return v
    
    class Config:
        allow_population_by_field_name = True

@app.get("/headers")
async def get_headers(headers: CommonHeaders = Header()):
    return {
        "User-Agent": headers.user_agent,
        "Accept-Language": headers.accept_language
    }

@app.get("/info")
async def get_info(response: Response, headers: CommonHeaders = Header()):
    current_time = datetime.now().isoformat()
    response.headers["X-Server-Time"] = current_time
    
    return {
        "message": "Добро пожаловать! Ваши заголовки успешно обработаны.",
        "headers": {
            "User-Agent": headers.user_agent,
            "Accept-Language": headers.accept_language
        }
    }