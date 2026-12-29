from pydantic import BaseModel, EmailStr

class RegisterData(BaseModel):
    email: EmailStr
    password: str