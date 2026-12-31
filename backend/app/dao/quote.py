from sqlmodel import Session, create_engine
from app.models import Quote_db, User_DB
from sqlmodel import Session, select


def create_quote_db(session: Session, quote : Quote_db, user : User_DB):
    assert user.id is not None
    session.add(quote)
    session.commit()
    session.refresh(quote)

