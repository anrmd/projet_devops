from pydantic import BaseModel, Field
from datetime import datetime

from datetime import date

class Quote(BaseModel):
    content : str
    date : datetime | None = None
    context : str | None = None


class Quote_db():
    id_user : int
    content : str
    date : date | None = None
    context : str | None = None

    def __init__(self, id_user, content, date, contex) -> None:
        self.id_user = id_user
        self.content = content
        self.date = date
        self.context = self.context