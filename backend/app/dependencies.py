import jwt
from fastapi import HTTPException, Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app.dao.user import get_user_by_id
from app.models import User_DB
from app.db import get_session
from app.services.auth import decode_token

bearer = HTTPBearer()


def get_current_user(credentials : HTTPAuthorizationCredentials = Depends(bearer), session = Depends(get_session)) -> User_DB:
    token = credentials.credentials
    try:
        id = decode_token(token=token)
    except jwt.InvalidTokenError:   # couvre aussi le token expiré
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    user = get_user_by_id(id=id, session=session)
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return user



def check_admin(user : User_DB = Depends(get_current_user)) -> User_DB:
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Forbidden")
    return user
