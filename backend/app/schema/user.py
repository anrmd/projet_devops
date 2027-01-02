from pydantic import BaseModel, EmailStr, Field

class User(BaseModel):
    id: int
    email: EmailStr
    is_admin: bool = False
    is_bloqued: bool = False