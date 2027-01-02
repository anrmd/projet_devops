from datetime import datetime, timezone
from pydantic import BaseModel, field_validator

class Quote(BaseModel):
    content : str
    author : str
    date : datetime | None = None
    context : str | None = None

    @field_validator("date")
    @classmethod
    def date_utc_par_defaut(cls, value : datetime | None) -> datetime | None:
        # la base refuse les dates sans fuseau horaire : on considère qu'elles sont en UTC
        if value is not None and value.utcoffset() is None:
            return value.replace(tzinfo=timezone.utc)
        return value
