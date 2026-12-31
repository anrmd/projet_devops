from pydantic import BaseModel, Field

class Quote(BaseModel):
    content : str
    author : str
    context : str | None = None
