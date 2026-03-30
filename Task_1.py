# Task_3.1
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

class UserCreate(BaseModel):
    name: str
    email: str
    age: Optional[int] = Field(None, gt=0)
    is_subscribe: Optional[bool] = None
    
@app.post("/create_user")
async def create_user(user: UserCreate):
    return user    