import os
import jwt
from app.models import User_DB
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv

load_dotenv()  
SECRET_KEY = os.environ["JWT_SECRET"]   


def create_token(user : User_DB):
    payload = {
        "sub": str(user.id),
        "exp": datetime.now(timezone.utc) + timedelta(hours=1),
        "iat": datetime.now(timezone.utc) 
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")



def decode_token(token) -> int:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return int(payload["sub"])
    
    except jwt.ExpiredSignatureError:
        raise Exception("Token expired")
    except jwt.InvalidTokenError:
        raise Exception("Invalid token")
