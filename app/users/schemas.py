from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    credit_limit: float


class UserLogin(BaseModel):
    email: EmailStr
    password: str
