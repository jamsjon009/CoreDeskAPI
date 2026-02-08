from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

# Request schema
class UserCreate(BaseModel):
    full_name: str
    first_name: str
    last_name: str
    email: EmailStr
    password: str
    role: Optional[str] = "member"

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class UserUpdate(BaseModel):
    full_name: Optional[str]
    first_name: Optional[str]
    last_name: Optional[str]
    email: Optional[EmailStr]
    password: Optional[str]
    role: Optional[str]
    is_active: Optional[bool]

# Response schema
class UserOut(BaseModel):
    id: int
    full_name: str
    first_name: str
    last_name: str
    email: EmailStr
    role: str
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        orm_mode = True
