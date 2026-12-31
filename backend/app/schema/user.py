from pydantic import BaseModel, EmailStr, Field

class User(BaseModel):
    id: int
    email: EmailStr
    password: str = Field(min_length=8)
    is_admin: bool = False
    is_bloqued: bool = False



    