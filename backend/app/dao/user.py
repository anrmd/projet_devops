from sqlmodel import Session, create_engine
from app.schema.auth import RegisterData
from app.models import User_DB
from app.services.auth import create_token, hash_password, verify_password
from sqlmodel import Session, select
from app.models import User_DB



def create_user(session: Session, user: RegisterData):
    new_user = User_DB(email=user.email, password_hash=hash_password(user.password))
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return create_token(new_user)


def get_user_by_email(session: Session, email: str) -> User_DB | None:
    return session.exec(select(User_DB).where(User_DB.email == email)).first()

def get_user_by_id(session: Session, id: int) -> User_DB | None:
    return session.exec(select(User_DB).where(User_DB.id == id)).first()


def check_password(user : RegisterData, session: Session):
    user_db = session.exec(select(User_DB).where(User_DB.email == user.email)).first()
    if not user_db:
        return False
    return verify_password(user.password, user_db.password_hash)
