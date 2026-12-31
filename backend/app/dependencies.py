from fastapi import HTTPException, Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app.dao.user import get_user_by_id
from app.models import User_DB
from app.db import get_session
from app.services.auth import decode_token

bearer = HTTPBearer()


def get_current_user(credentials : HTTPAuthorizationCredentials = Depends(bearer), session = Depends(get_session)) -> User_DB:
    token = credentials.credentials
    id = decode_token(token=token)
    user = get_user_by_id(id=id, session=session)
    assert user is not None
    return user



def check_admin(token : str):
    #user = getUserInDb(token)
    #if user is not admin:
        #raise HTTPException(status_code=403, detail="Forbidden")

    #return user
    
    if token == "abc":
        user = {
                "id":12,
                "name":"tutur"
                }
        return user

    raise HTTPException(status_code=403, detail="Forbidden")
