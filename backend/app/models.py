from sqlmodel import Field, SQLModel
from datetime import datetime, timezone

class User_DB(SQLModel, table=True):
    __tablename__ = "users"

    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(unique=True)
    password_hash: str
    is_admin: bool = False
    is_blocked: bool = False



class Quote_db(SQLModel, table=True):
    __tablename__ = "quotes"

    id: int | None = Field(default=None, primary_key=True)
    id_user: int = Field(foreign_key="users.id")
    content: str
    author : str

    date: datetime | None = None   # date de la dinguerie (optionnelle)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))   # date d'enregistrement
    context: str | None = None
    hide : bool = False