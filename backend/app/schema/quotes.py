from pydantic import BaseModel, Field
from datetime import datetime

from datetime import date

class Quote(BaseModel):
    content : str
    author : str
    context : str | None = None
